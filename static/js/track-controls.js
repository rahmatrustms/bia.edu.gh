const playbackStorageKey = "bia-current-playback";

window.biaPlaybackState = Object.freeze({
  load() {
    let serialized;
    try {
      serialized = localStorage.getItem(playbackStorageKey);
    } catch (error) {
      console.error("Could not read saved playback state.", error);
      return null;
    }
    if (!serialized) return null;

    try {
      const state = JSON.parse(serialized);
      if (
        state &&
        typeof state.trackId === "string" &&
        Number.isFinite(state.currentTime) &&
        state.currentTime >= 0 &&
        typeof state.isPlaying === "boolean"
      ) {
        return state;
      }
      console.warn("Ignoring invalid saved playback state.");
    } catch (error) {
      console.error("Could not parse saved playback state.", error);
    }
    return null;
  },
  save(trackId, currentTime, isPlaying) {
    if (
      trackId === undefined ||
      trackId === null ||
      !Number.isFinite(currentTime) ||
      currentTime < 0 ||
      typeof isPlaying !== "boolean"
    ) {
      console.error("Could not save invalid playback state.");
      return;
    }
    try {
      localStorage.setItem(playbackStorageKey, JSON.stringify({
        trackId: String(trackId),
        currentTime,
        isPlaying,
      }));
    } catch (error) {
      console.error("Could not save playback state.", error);
    }
  },
  clear() {
    try {
      localStorage.removeItem(playbackStorageKey);
    } catch (error) {
      console.error("Could not clear playback state.", error);
    }
  },
});

const trackElements = [...document.querySelectorAll("[data-track-id][data-audio-url]")];
const formatTrackDuration = seconds =>
  `${Math.floor(seconds / 60)}:${String(seconds % 60).padStart(2, "0")}`;

function updateTrackDuration(trackId, duration) {
  if (!Number.isFinite(duration) || duration <= 0) return;
  const seconds = Math.round(duration);
  const matchingElements = trackElements.filter(element => element.dataset.trackId === trackId);
  const durationChanged = matchingElements.some(
    element => Number(element.dataset.trackDuration) !== seconds
  );
  matchingElements.forEach(element => {
    element.dataset.trackDuration = String(seconds);
    element.querySelectorAll("[data-duration-label]").forEach(label => {
      label.textContent = formatTrackDuration(seconds);
    });
  });
  if (!durationChanged) return;

  // Duration is updated in the current page only; API writes are disabled in v1.0.0.
}

function detectTrackDuration(element) {
  return new Promise(resolve => {
    const audio = new Audio();
    audio.preload = "metadata";
    let timeoutId;
    const finish = duration => {
      clearTimeout(timeoutId);
      audio.removeEventListener("loadedmetadata", onMetadata);
      audio.removeEventListener("error", onError);
      audio.removeAttribute("src");
      audio.load();
      resolve(duration);
    };
    const onMetadata = () => finish(Number.isFinite(audio.duration) ? audio.duration : null);
    const onError = () => {
      console.error(`Could not detect duration for track ${element.dataset.trackId}.`, audio.error);
      finish(null);
    };
    audio.addEventListener("loadedmetadata", onMetadata, { once: true });
    audio.addEventListener("error", onError, { once: true });
    timeoutId = setTimeout(() => {
      console.error(`Timed out detecting duration for track ${element.dataset.trackId}.`);
      finish(null);
    }, 20000);
    audio.src = element.dataset.audioUrl;
  });
}

async function detectMissingTrackDurations() {
  const missing = trackElements.filter(element => Number(element.dataset.trackDuration) <= 0);
  const unique = [...new Map(missing.map(element => [element.dataset.trackId, element])).values()];
  let next = 0;
  const worker = async () => {
    while (next < unique.length) {
      const element = unique[next++];
      const duration = await detectTrackDuration(element);
      if (duration !== null) updateTrackDuration(element.dataset.trackId, duration);
    }
  };
  await Promise.all(Array.from({ length: Math.min(3, unique.length) }, worker));
}

const homeTrackCards = [...document.querySelectorAll(".home-audio-card[data-audio-url]")];
if (homeTrackCards.length) {
  const player = new Audio();
  const mediaSession = "mediaSession" in navigator ? navigator.mediaSession : null;
  let activeCard = null;
  let leavingPage = false;
  let pendingRestore = false;
  let shouldResumePlayback = false;
  let suppressPauseSave = false;
  let lastSavedSecond = -1;
  const setMediaActionHandler = (action, handler) => {
    if (!mediaSession) return;
    try {
      mediaSession.setActionHandler(action, handler);
    } catch (error) {
      console.warn(`Media action "${action}" is not supported.`, error);
    }
  };
  const setPlayState = (card, playing) => {
    const button = card.querySelector("[data-track-play]");
    if (!button) return;
    button.setAttribute("aria-label", `${playing ? "Pause" : "Play"} ${card.querySelector("h3").textContent}`);
    button.title = playing ? "Pause" : "Play";
    window.setLucideIcon(button, playing ? "pause" : "play", playing ? "Ⅱ" : "▶");
  };
  const updateMediaSession = card => {
    if (!mediaSession || !("MediaMetadata" in window)) return;
    const image = card.querySelector("img")?.currentSrc || card.querySelector("img")?.src;
    mediaSession.metadata = new MediaMetadata({
      title: card.querySelector("h3").textContent.trim(),
      artist: card.querySelector(".home-audio-info p").textContent.trim(),
      album: "Breman Islamic Academy",
      artwork: image ? [{ src: window.biaMediaArtworkUrl(image) }] : [],
    });
  };
  const savePlayback = isPlaying => {
    if (!activeCard) return;
    window.biaPlaybackState.save(
      activeCard.dataset.trackId,
      Number.isFinite(player.currentTime) ? player.currentTime : 0,
      isPlaying
    );
  };
  const playCard = async (card, restoring = false) => {
    pendingRestore = false;
    shouldResumePlayback = true;
    if (activeCard && activeCard !== card) setPlayState(activeCard, false);
    activeCard = card;
    updateMediaSession(card);
    if (player.src !== new URL(card.dataset.audioUrl, location.href).href) {
      suppressPauseSave = !player.paused;
      player.src = card.dataset.audioUrl;
      player.load();
    }
    savePlayback(true);
    try {
      await player.play();
      card.querySelector("[data-playback-status]").textContent = "";
    } catch (error) {
      setPlayState(card, false);
      card.querySelector("[data-playback-status]").textContent = restoring
        ? "Autoplay was blocked. Press play to resume."
        : "Playback unavailable";
      console.error(`Could not play track ${card.dataset.trackId}.`, error);
    }
  };
  homeTrackCards.forEach(card => {
    card.querySelector("[data-track-play]").addEventListener("click", async () => {
      if (activeCard === card && !player.paused) {
        player.pause();
        return;
      }
      await playCard(card);
    });
  });
  player.addEventListener("play", () => {
    shouldResumePlayback = true;
    savePlayback(true);
    if (mediaSession) mediaSession.playbackState = "playing";
    if (activeCard) setPlayState(activeCard, true);
  });
  player.addEventListener("pause", () => {
    if (suppressPauseSave) {
      suppressPauseSave = false;
      return;
    }
    if (!leavingPage) {
      shouldResumePlayback = false;
      savePlayback(false);
    }
    if (mediaSession) mediaSession.playbackState = "paused";
    if (activeCard) setPlayState(activeCard, false);
  });
  player.addEventListener("timeupdate", () => {
    if (pendingRestore) return;
    const second = Math.floor(player.currentTime);
    if (second === lastSavedSecond) return;
    lastSavedSecond = second;
    savePlayback(shouldResumePlayback);
  });
  player.addEventListener("ended", () => {
    shouldResumePlayback = false;
    window.biaPlaybackState.clear();
    if (activeCard) setPlayState(activeCard, false);
  });
  player.addEventListener("error", () => {
    if (activeCard) {
      if (mediaSession) mediaSession.playbackState = "paused";
      setPlayState(activeCard, false);
      activeCard.querySelector("[data-playback-status]").textContent = "Track unavailable";
    }
  });
  setMediaActionHandler("play", () => activeCard && playCard(activeCard));
  setMediaActionHandler("pause", () => player.pause());
  setMediaActionHandler("previoustrack", () => {
    const index = homeTrackCards.indexOf(activeCard);
    if (index >= 0) return playCard(homeTrackCards[(index - 1 + homeTrackCards.length) % homeTrackCards.length]);
  });
  setMediaActionHandler("nexttrack", () => {
    const index = homeTrackCards.indexOf(activeCard);
    if (index >= 0) return playCard(homeTrackCards[(index + 1) % homeTrackCards.length]);
  });

  const restorePlayback = () => {
    leavingPage = true;
    if (activeCard && !player.ended && !pendingRestore) {
      savePlayback(shouldResumePlayback);
    }
  };
  window.addEventListener("beforeunload", restorePlayback);
  window.addEventListener("pagehide", restorePlayback);
  window.addEventListener("pageshow", () => { leavingPage = false; });

  const savedPlayback = window.biaPlaybackState.load();
  const savedCard = savedPlayback && homeTrackCards.find(
    card => card.dataset.trackId === savedPlayback.trackId
  );
  if (savedCard) {
    activeCard = savedCard;
    shouldResumePlayback = savedPlayback.isPlaying;
    pendingRestore = true;
    updateMediaSession(savedCard);
    player.addEventListener("loadedmetadata", () => {
      if (activeCard !== savedCard) return;
      const position = Number.isFinite(player.duration)
        ? Math.min(savedPlayback.currentTime, Math.max(0, player.duration - 0.1))
        : savedPlayback.currentTime;
      player.currentTime = position;
      pendingRestore = false;
      if (savedPlayback.isPlaying) {
        void playCard(savedCard, true);
      } else {
        const minutes = Math.floor(position / 60);
        const seconds = String(Math.floor(position % 60)).padStart(2, "0");
        savedCard.querySelector("[data-playback-status]").textContent =
          `Paused at ${minutes}:${seconds}. Press play to resume.`;
      }
    }, { once: true });
    player.src = savedCard.dataset.audioUrl;
    player.load();
  }
}

if (trackElements.length) detectMissingTrackDurations();
