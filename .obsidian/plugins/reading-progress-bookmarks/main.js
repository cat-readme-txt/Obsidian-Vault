var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// src/main.ts
var main_exports = {};
__export(main_exports, {
  default: () => ReadingProgressPlugin
});
module.exports = __toCommonJS(main_exports);
var import_obsidian4 = require("obsidian");

// src/debug-logger.ts
var DEFAULT_MAX_BYTES = 512 * 1024;
var LocalDebugLogger = class {
  constructor(backend, path, enabled, maxBytes = DEFAULT_MAX_BYTES) {
    this.backend = backend;
    this.path = path;
    this.maxBytes = maxBytes;
    this.queue = Promise.resolve();
    this.sessionId = `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
    this.enabled = enabled;
  }
  getPath() {
    return this.path;
  }
  isEnabled() {
    return this.enabled;
  }
  setEnabled(enabled) {
    this.enabled = enabled;
  }
  log(event, details = {}) {
    if (!this.enabled) return;
    const line = `${JSON.stringify({
      timestamp: (/* @__PURE__ */ new Date()).toISOString(),
      sessionId: this.sessionId,
      event,
      ...details
    })}
`;
    this.queue = this.queue.then(() => this.writeLine(line)).catch((error) => {
      console.error("\u9605\u8BFB\u8FDB\u5EA6\u8C03\u8BD5\u65E5\u5FD7\u5199\u5165\u5931\u8D25", error);
    });
  }
  async flush() {
    await this.queue;
  }
  async clear() {
    this.queue = this.queue.then(async () => {
      const backupPath = `${this.path}.1`;
      if (await this.backend.exists(this.path)) await this.backend.remove(this.path);
      if (await this.backend.exists(backupPath)) await this.backend.remove(backupPath);
    });
    await this.queue;
  }
  async writeLine(line) {
    var _a, _b;
    const exists = await this.backend.exists(this.path);
    if (!exists) {
      await this.backend.write(this.path, line);
      return;
    }
    const currentSize = (_b = (_a = await this.backend.stat(this.path)) == null ? void 0 : _a.size) != null ? _b : 0;
    const lineSize = new TextEncoder().encode(line).byteLength;
    if (currentSize + lineSize > this.maxBytes) await this.rotate();
    await this.backend.append(this.path, line);
  }
  async rotate() {
    const backupPath = `${this.path}.1`;
    if (await this.backend.exists(backupPath)) await this.backend.remove(backupPath);
    if (await this.backend.exists(this.path)) await this.backend.rename(this.path, backupPath);
  }
};

// src/i18n.ts
var ZH_MESSAGES = {
  commandSetBookmark: "\u6DFB\u52A0\u6216\u66F4\u65B0\u5F53\u524D\u4F4D\u7F6E\u4E66\u7B7E",
  commandGoToBookmark: "\u8DF3\u8F6C\u5230\u5F53\u524D\u6587\u4EF6\u4E66\u7B7E",
  commandRemoveBookmark: "\u5220\u9664\u5F53\u524D\u6587\u4EF6\u4E66\u7B7E",
  commandResetProgress: "\u91CD\u7F6E\u5F53\u524D\u6587\u4EF6\u9605\u8BFB\u8FDB\u5EA6",
  menuSetBookmark: "\u6DFB\u52A0\u6216\u66F4\u65B0\u5F53\u524D\u4F4D\u7F6E\u4E66\u7B7E",
  menuGoToBookmark: "\u8DF3\u8F6C\u5230\u4E66\u7B7E",
  menuRemoveBookmark: "\u5220\u9664\u4E66\u7B7E",
  menuResetProgress: "\u91CD\u7F6E\u9605\u8BFB\u8FDB\u5EA6",
  noticeNoBookmark: "\u5F53\u524D\u6587\u4EF6\u8FD8\u6CA1\u6709\u4E66\u7B7E",
  noticeBookmarkRemoved: "\u5DF2\u5220\u9664\u5F53\u524D\u6587\u4EF6\u4E66\u7B7E",
  noticeProgressReset: "\u5DF2\u91CD\u7F6E\u5F53\u524D\u6587\u4EF6\u9605\u8BFB\u8FDB\u5EA6",
  noticeBookmarkSaved: "\u5DF2\u4FDD\u5B58\u4E66\u7B7E",
  noticeBookmarkOpened: "\u5DF2\u8DF3\u8F6C\u5230\u4E66\u7B7E",
  noticeDebugLogsDeleted: "\u5DF2\u5220\u9664\u9605\u8BFB\u8FDB\u5EA6\u8C03\u8BD5\u65E5\u5FD7",
  noticeDebugLogsDeleteFailed: "\u8C03\u8BD5\u65E5\u5FD7\u5220\u9664\u5931\u8D25\uFF0C\u8BF7\u67E5\u770B\u5F00\u53D1\u8005\u63A7\u5236\u53F0",
  settingAutoResumeName: "\u81EA\u52A8\u6062\u590D\u9605\u8BFB\u4F4D\u7F6E",
  settingAutoResumeDesc: "\u91CD\u65B0\u6253\u5F00 Markdown \u6216 PDF \u540E\u56DE\u5230\u4E0A\u6B21\u9605\u8BFB\u4F4D\u7F6E\u3002",
  settingReuseTabsName: "\u907F\u514D\u91CD\u590D\u6253\u5F00\u540C\u4E00\u6587\u4EF6",
  settingReuseTabsDesc: "\u6253\u5F00\u5DF2\u6253\u5F00\u7684 Markdown \u6216 PDF \u65F6\u6FC0\u6D3B\u73B0\u6709\u6807\u7B7E\u9875\u3002",
  settingRestartName: "\u8BFB\u5B8C\u540E\u4ECE\u9876\u90E8\u5F00\u59CB",
  settingRestartDesc: "\u9605\u8BFB\u8FDB\u5EA6\u8FBE\u5230\u5B8C\u6210\u9608\u503C\u540E\uFF0C\u4E0B\u6B21\u6253\u5F00\u4ECE\u9876\u90E8\u5F00\u59CB\u4E00\u6B21\u3002",
  settingThresholdName: "\u5B8C\u6210\u9608\u503C",
  settingThresholdDesc: "\u8BBE\u7F6E\u4E3A 50% \u5230 100%\u3002",
  settingDebugName: "\u672C\u5730\u8C03\u8BD5\u65E5\u5FD7",
  settingDeleteLogsName: "\u5220\u9664\u8C03\u8BD5\u65E5\u5FD7",
  settingDeleteLogsDesc: "\u5220\u9664\u5F53\u524D\u65E5\u5FD7\u548C\u8F6E\u8F6C\u5907\u4EFD\uFF0C\u4E0D\u5F71\u54CD\u9605\u8BFB\u8FDB\u5EA6\u4E0E\u4E66\u7B7E\u3002",
  settingDeleteLogsButton: "\u5220\u9664\u65E5\u5FD7",
  statusLineUnit: "\u884C",
  statusPageUnit: "\u9875",
  statusLineLoading: "\u884C\u53F7\u52A0\u8F7D\u4E2D",
  statusPageLoading: "\u9875\u7801\u52A0\u8F7D\u4E2D",
  statusBookmark: "\u4E66\u7B7E",
  debugDescription: (path) => `\u9009\u62E9\u542F\u7528\u540E\uFF0C\u8BB0\u5F55\u5DE5\u4F5C\u533A\u4E8B\u4EF6\u3001\u89C6\u56FE\u7C7B\u578B\u548C\u6587\u4EF6\u8DEF\u5F84\u5230 ${path}\u3002\u4E0D\u8BB0\u5F55\u6B63\u6587\u3001\u9009\u533A\u6216\u51ED\u636E\u3002`
};
var EN_MESSAGES = {
  commandSetBookmark: "Add or update bookmark at current position",
  commandGoToBookmark: "Go to bookmark in current file",
  commandRemoveBookmark: "Remove bookmark from current file",
  commandResetProgress: "Reset reading progress for current file",
  menuSetBookmark: "Add or update bookmark here",
  menuGoToBookmark: "Go to bookmark",
  menuRemoveBookmark: "Remove bookmark",
  menuResetProgress: "Reset reading progress",
  noticeNoBookmark: "The current file has no bookmark",
  noticeBookmarkRemoved: "Bookmark removed from the current file",
  noticeProgressReset: "Reading progress reset for the current file",
  noticeBookmarkSaved: "Bookmark saved",
  noticeBookmarkOpened: "Moved to bookmark",
  noticeDebugLogsDeleted: "Reading progress debug logs deleted",
  noticeDebugLogsDeleteFailed: "Could not delete debug logs. Check the developer console.",
  settingAutoResumeName: "Resume reading position",
  settingAutoResumeDesc: "Return to the last reading position when reopening Markdown or PDF files.",
  settingReuseTabsName: "Reuse an open tab",
  settingReuseTabsDesc: "Activate an existing tab when opening the same Markdown or PDF file.",
  settingRestartName: "Restart after completion",
  settingRestartDesc: "Open from the top once after reading progress reaches the completion threshold.",
  settingThresholdName: "Completion threshold",
  settingThresholdDesc: "Choose a value from 50% to 100%.",
  settingDebugName: "Local debug logging",
  settingDeleteLogsName: "Delete debug logs",
  settingDeleteLogsDesc: "Delete the current log and its rotated backup without changing progress or bookmarks.",
  settingDeleteLogsButton: "Delete logs",
  statusLineUnit: "lines",
  statusPageUnit: "pages",
  statusLineLoading: "line loading",
  statusPageLoading: "page loading",
  statusBookmark: "bookmark",
  debugDescription: (path) => `When enabled, workspace events, view types, and file paths are written to ${path}. Note content, selections, and credentials are excluded.`
};
function getMessages(locale) {
  return locale.toLowerCase().startsWith("zh") ? ZH_MESSAGES : EN_MESSAGES;
}

// src/settings.ts
var import_obsidian = require("obsidian");
var ReadingProgressSettingTab = class extends import_obsidian.PluginSettingTab {
  constructor(app, plugin, store, debugLogger, messages) {
    super(app, plugin);
    this.store = store;
    this.debugLogger = debugLogger;
    this.messages = messages;
  }
  getSettingDefinitions() {
    const readOnly = () => this.store.isReadOnly();
    return [
      {
        name: this.messages.settingAutoResumeName,
        desc: this.messages.settingAutoResumeDesc,
        control: {
          type: "toggle",
          key: "autoResume",
          disabled: readOnly
        }
      },
      {
        name: this.messages.settingReuseTabsName,
        desc: this.messages.settingReuseTabsDesc,
        control: {
          type: "toggle",
          key: "reuseOpenTabs",
          disabled: readOnly
        }
      },
      {
        name: this.messages.settingRestartName,
        desc: this.messages.settingRestartDesc,
        control: {
          type: "toggle",
          key: "restartFromTopOnComplete",
          disabled: readOnly
        }
      },
      {
        name: this.messages.settingThresholdName,
        desc: this.messages.settingThresholdDesc,
        control: {
          type: "slider",
          key: "completionThresholdPercent",
          min: 50,
          max: 100,
          step: 1,
          displayFormat: (value) => `${Math.round(value)}%`,
          disabled: () => readOnly() || !this.store.getData().settings.restartFromTopOnComplete
        }
      },
      {
        name: this.messages.settingDebugName,
        desc: this.messages.debugDescription(this.debugLogger.getPath()),
        control: {
          type: "toggle",
          key: "debugLogging",
          disabled: readOnly
        }
      },
      {
        name: this.messages.settingDeleteLogsName,
        desc: this.messages.settingDeleteLogsDesc,
        render: (setting) => {
          this.addDeleteLogsButton(setting);
        }
      }
    ];
  }
  getControlValue(key) {
    const settings = this.store.getData().settings;
    switch (key) {
      case "autoResume":
        return settings.autoResume;
      case "reuseOpenTabs":
        return settings.reuseOpenTabs;
      case "restartFromTopOnComplete":
        return settings.restartFromTopOnComplete;
      case "completionThresholdPercent":
        return Math.round(settings.completionThreshold * 100);
      case "debugLogging":
        return settings.debugLogging;
      default:
        return void 0;
    }
  }
  async setControlValue(key, value) {
    switch (key) {
      case "autoResume":
        if (typeof value !== "boolean") return;
        this.store.updateSettings({ autoResume: value });
        break;
      case "reuseOpenTabs":
        if (typeof value !== "boolean") return;
        this.store.updateSettings({ reuseOpenTabs: value });
        break;
      case "restartFromTopOnComplete":
        if (typeof value !== "boolean") return;
        this.store.updateSettings({ restartFromTopOnComplete: value });
        await this.flushSettings();
        this.refreshDomState();
        return;
      case "completionThresholdPercent":
        if (typeof value !== "number") return;
        this.store.updateSettings({ completionThreshold: value / 100 });
        break;
      case "debugLogging":
        if (typeof value !== "boolean") return;
        await this.setDebugLogging(value);
        return;
      default:
        return;
    }
    await this.flushSettings();
  }
  display() {
    this.containerEl.empty();
    const settings = this.store.getData().settings;
    const disabled = this.store.isReadOnly();
    new import_obsidian.Setting(this.containerEl).setName(this.messages.settingAutoResumeName).setDesc(this.messages.settingAutoResumeDesc).addToggle(
      (toggle) => toggle.setValue(settings.autoResume).setDisabled(disabled).onChange(async (autoResume) => {
        this.store.updateSettings({ autoResume });
        await this.flushSettings();
      })
    );
    new import_obsidian.Setting(this.containerEl).setName(this.messages.settingReuseTabsName).setDesc(this.messages.settingReuseTabsDesc).addToggle(
      (toggle) => toggle.setValue(settings.reuseOpenTabs).setDisabled(disabled).onChange(async (reuseOpenTabs) => {
        this.store.updateSettings({ reuseOpenTabs });
        await this.flushSettings();
      })
    );
    new import_obsidian.Setting(this.containerEl).setName(this.messages.settingRestartName).setDesc(this.messages.settingRestartDesc).addToggle(
      (toggle) => toggle.setValue(settings.restartFromTopOnComplete).setDisabled(disabled).onChange(async (restartFromTopOnComplete) => {
        this.store.updateSettings({ restartFromTopOnComplete });
        await this.flushSettings();
        this.display();
      })
    );
    new import_obsidian.Setting(this.containerEl).setName(this.messages.settingThresholdName).setDesc(this.messages.settingThresholdDesc).addSlider(
      (slider) => slider.setLimits(50, 100, 1).setValue(Math.round(settings.completionThreshold * 100)).setDisabled(disabled || !settings.restartFromTopOnComplete).onChange(async (completionThreshold) => {
        this.store.updateSettings({ completionThreshold: completionThreshold / 100 });
        await this.flushSettings();
      })
    );
    new import_obsidian.Setting(this.containerEl).setName(this.messages.settingDebugName).setDesc(this.messages.debugDescription(this.debugLogger.getPath())).addToggle(
      (toggle) => toggle.setValue(settings.debugLogging).setDisabled(disabled).onChange(async (debugLogging) => {
        await this.setDebugLogging(debugLogging);
      })
    );
    const deleteLogsSetting = new import_obsidian.Setting(this.containerEl).setName(this.messages.settingDeleteLogsName).setDesc(this.messages.settingDeleteLogsDesc);
    this.addDeleteLogsButton(deleteLogsSetting);
  }
  addDeleteLogsButton(setting) {
    setting.addButton((button) => {
      button.setButtonText(this.messages.settingDeleteLogsButton).onClick(async () => this.deleteDebugLogs(button));
      const compatibleButton = button;
      if (typeof compatibleButton.setDestructive === "function") {
        compatibleButton.setDestructive.call(button);
      } else {
        button.buttonEl.addClass("mod-warning");
      }
    });
  }
  async deleteDebugLogs(button) {
    button.setDisabled(true);
    try {
      await this.debugLogger.clear();
      new import_obsidian.Notice(this.messages.noticeDebugLogsDeleted);
    } catch (error) {
      console.error("\u9605\u8BFB\u8FDB\u5EA6\u8C03\u8BD5\u65E5\u5FD7\u5220\u9664\u5931\u8D25", error);
      new import_obsidian.Notice(this.messages.noticeDebugLogsDeleteFailed);
    } finally {
      button.setDisabled(false);
    }
  }
  async setDebugLogging(debugLogging) {
    if (debugLogging) {
      this.debugLogger.setEnabled(true);
      this.debugLogger.log("debug.enabled", { source: "settings" });
    } else {
      this.debugLogger.log("debug.disabled", { source: "settings" });
      await this.debugLogger.flush();
      this.debugLogger.setEnabled(false);
    }
    this.store.setDebugLogging(debugLogging);
    await this.flushSettings();
  }
  async flushSettings() {
    try {
      await this.store.flush();
    } catch (error) {
      console.error("\u9605\u8BFB\u8FDB\u5EA6\u8BBE\u7F6E\u4FDD\u5B58\u5931\u8D25", error);
    }
  }
};

// src/model.ts
var DEFAULT_DATA = {
  version: 3,
  settings: {
    autoResume: true,
    reuseOpenTabs: false,
    completionThreshold: 0.98,
    restartFromTopOnComplete: true,
    debugLogging: false
  },
  positions: {},
  bookmarks: {}
};
function clamp(value, min, max) {
  return Math.min(max, Math.max(min, value));
}
function calculateProgress(scrollTop, scrollHeight, clientHeight) {
  const available = scrollHeight - clientHeight;
  if (available <= 0) return 1;
  return clamp(scrollTop / available, 0, 1);
}
function normalizeData(value) {
  if (!isRecord(value)) return { data: structuredClone(DEFAULT_DATA), readOnly: false };
  const version = readNumber(value.version, 1);
  const settings = readSettings(value, version);
  return {
    data: {
      version: 3,
      settings,
      positions: readPositionRecord(value.positions),
      bookmarks: readBookmarkRecord(value.bookmarks)
    },
    readOnly: version > 3
  };
}
function recordPosition(data, path, position, threshold) {
  data.positions[path] = {
    ...position,
    restartFromTopOnNextOpen: position.progress >= threshold
  };
}
function consumeOpenAction(data, path, options) {
  const position = data.positions[path];
  if (!position) return { type: "none" };
  if (options.deepLink) {
    if (position.restartFromTopOnNextOpen) position.restartFromTopOnNextOpen = false;
    return { type: "none" };
  }
  if (position.restartFromTopOnNextOpen) {
    position.restartFromTopOnNextOpen = false;
    return { type: "top" };
  }
  if (options.autoResume) return { type: "restore", position };
  return { type: "none" };
}
function movePath(data, oldPath, newPath) {
  const position = data.positions[oldPath];
  if (position) {
    data.positions[newPath] = position;
    delete data.positions[oldPath];
  }
  const bookmark = data.bookmarks[oldPath];
  if (bookmark) {
    data.bookmarks[newPath] = bookmark;
    delete data.bookmarks[oldPath];
  }
}
function resetPosition(data, path) {
  delete data.positions[path];
}
function removePath(data, path) {
  resetPosition(data, path);
  delete data.bookmarks[path];
}
function readSettings(value, version) {
  const settings = isRecord(value.settings) ? value.settings : {};
  const autoResume = version === 1 ? value.autoResume !== false : settings.autoResume !== false;
  return {
    autoResume,
    reuseOpenTabs: settings.reuseOpenTabs === true,
    completionThreshold: readThreshold(settings.completionThreshold),
    restartFromTopOnComplete: settings.restartFromTopOnComplete !== false,
    debugLogging: settings.debugLogging === true
  };
}
function readThreshold(value) {
  if (typeof value !== "number" || !Number.isFinite(value)) {
    return DEFAULT_DATA.settings.completionThreshold;
  }
  return clamp(value, 0, 1);
}
function readPositionRecord(value) {
  if (!isRecord(value)) return {};
  const result = {};
  for (const [path, item] of Object.entries(value)) {
    const position = readPosition(item);
    if (position) result[path] = position;
  }
  return result;
}
function readBookmarkRecord(value) {
  if (!isRecord(value)) return {};
  const result = {};
  for (const [path, item] of Object.entries(value)) {
    const position = readPosition(item);
    if (!position || !isRecord(item)) continue;
    result[path] = {
      ...position,
      createdAt: readNumber(item.createdAt, position.updatedAt)
    };
  }
  return result;
}
function readPosition(value) {
  if (!isRecord(value) || value.kind !== "markdown" && value.kind !== "pdf") {
    return null;
  }
  const position = {
    kind: value.kind,
    progress: clamp(readNumber(value.progress, 0), 0, 1),
    scrollTop: Math.max(0, readNumber(value.scrollTop, 0)),
    updatedAt: readNumber(value.updatedAt, 0),
    fileMtime: readNumber(value.fileMtime, 0)
  };
  if (typeof value.restartFromTopOnNextOpen === "boolean") {
    position.restartFromTopOnNextOpen = value.restartFromTopOnNextOpen;
  }
  if (value.mode === "preview" || value.mode === "source") position.mode = value.mode;
  copyOptionalNumber(value, position, "line", 1);
  copyOptionalNumber(value, position, "totalLines", 1);
  copyOptionalNumber(value, position, "page", 1);
  copyOptionalNumber(value, position, "totalPages", 1);
  copyOptionalNumber(value, position, "pageOffset", 0, 1);
  return position;
}
function copyOptionalNumber(source, target, key, min, max = Number.POSITIVE_INFINITY) {
  const value = source[key];
  if (typeof value === "number" && Number.isFinite(value)) {
    target[key] = clamp(value, min, max);
  }
}
function readNumber(value, fallback) {
  return typeof value === "number" && Number.isFinite(value) ? value : fallback;
}
function isRecord(value) {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

// src/timers.ts
function setPluginTimeout(callback, delay) {
  return window.setTimeout(callback, delay);
}
function clearPluginTimeout(handle) {
  window.clearTimeout(handle);
}

// src/store.ts
var ReadingStateStore = class _ReadingStateStore {
  constructor(backend, data, readOnly, debounceMs) {
    this.backend = backend;
    this.data = data;
    this.readOnly = readOnly;
    this.debounceMs = debounceMs;
    this.timer = null;
    this.inFlightSave = null;
    this.dirty = false;
    this.changeVersion = 0;
  }
  static async load(backend, debounceMs) {
    const normalized = normalizeData(await backend.loadData());
    return new _ReadingStateStore(backend, normalized.data, normalized.readOnly, debounceMs);
  }
  getData() {
    return this.data;
  }
  isReadOnly() {
    return this.readOnly;
  }
  getPosition(path) {
    return this.data.positions[path];
  }
  getBookmark(path) {
    return this.data.bookmarks[path];
  }
  updateSettings(settings) {
    Object.assign(this.data.settings, settings);
    this.scheduleSave();
  }
  setDebugLogging(enabled) {
    this.data.settings.debugLogging = enabled;
    this.scheduleSave();
  }
  savePosition(path, position) {
    recordPosition(
      this.data,
      path,
      position,
      this.data.settings.restartFromTopOnComplete ? this.data.settings.completionThreshold : Number.POSITIVE_INFINITY
    );
    this.scheduleSave();
  }
  setBookmark(path, position) {
    recordPosition(
      this.data,
      path,
      position,
      this.data.settings.restartFromTopOnComplete ? this.data.settings.completionThreshold : Number.POSITIVE_INFINITY
    );
    this.data.bookmarks[path] = { ...position, createdAt: Date.now() };
    this.scheduleSave();
  }
  removeBookmark(path) {
    if (!this.data.bookmarks[path]) return;
    delete this.data.bookmarks[path];
    this.scheduleSave();
  }
  consumeOpen(path, deepLink) {
    var _a;
    const shouldPersist = ((_a = this.data.positions[path]) == null ? void 0 : _a.restartFromTopOnNextOpen) === true;
    const action = consumeOpenAction(this.data, path, {
      deepLink,
      autoResume: this.data.settings.autoResume
    });
    if (shouldPersist) this.scheduleSave();
    return action;
  }
  resetPosition(path) {
    if (!this.data.positions[path]) return;
    resetPosition(this.data, path);
    this.scheduleSave();
  }
  renamePath(oldPath, newPath) {
    if (oldPath === newPath) return;
    if (!this.data.positions[oldPath] && !this.data.bookmarks[oldPath]) return;
    movePath(this.data, oldPath, newPath);
    this.scheduleSave();
  }
  deletePath(path) {
    if (!this.data.positions[path] && !this.data.bookmarks[path]) return;
    removePath(this.data, path);
    this.scheduleSave();
  }
  async flush() {
    this.cancelTimer();
    if (!this.dirty || this.readOnly) return;
    if (this.inFlightSave) {
      await this.inFlightSave;
      return this.flush();
    }
    const savedChangeVersion = this.changeVersion;
    const save = this.backend.saveData(this.data);
    this.inFlightSave = save;
    try {
      await save;
      if (this.changeVersion === savedChangeVersion) this.dirty = false;
    } catch (error) {
      this.dirty = true;
      throw error;
    } finally {
      if (this.inFlightSave === save) this.inFlightSave = null;
    }
  }
  async destroy() {
    this.cancelTimer();
    await this.flush();
  }
  scheduleSave() {
    this.dirty = true;
    this.changeVersion += 1;
    if (this.readOnly) return;
    this.cancelTimer();
    this.timer = setPluginTimeout(() => {
      this.timer = null;
      void this.flush().catch(() => void 0);
    }, this.debounceMs);
  }
  cancelTimer() {
    if (this.timer === null) return;
    clearPluginTimeout(this.timer);
    this.timer = null;
  }
};

// src/status-bar.ts
var import_obsidian2 = require("obsidian");

// src/action-availability.ts
function canUseReadingAction(action, { hasTracker, hasBookmark }) {
  if (!hasTracker) return false;
  if (action === "goToBookmark" || action === "removeBookmark") return hasBookmark;
  return true;
}
function shouldOpenStatusMenu(event) {
  return event.key === "Enter" || event.key === " ";
}

// src/status-format.ts
function formatReadingStatus(position, bookmark, messages = ZH_MESSAGES) {
  const percent = Math.round(position.progress * 100);
  if (position.kind === "pdf") {
    const page = position.page && position.totalPages ? `${position.page}/${position.totalPages} ${messages.statusPageUnit}` : messages.statusPageLoading;
    const mark2 = (bookmark == null ? void 0 : bookmark.page) ? ` \xB7 ${messages.statusBookmark} ${bookmark.page} ${messages.statusPageUnit}` : "";
    return `PDF ${percent}% \xB7 ${page}${mark2}`;
  }
  const line = position.line && position.totalLines ? `${position.line}/${position.totalLines} ${messages.statusLineUnit}` : messages.statusLineLoading;
  const mark = (bookmark == null ? void 0 : bookmark.line) ? ` \xB7 ${messages.statusBookmark} ${bookmark.line} ${messages.statusLineUnit}` : "";
  return `MD ${percent}% \xB7 ${line}${mark}`;
}

// src/status-bar.ts
var StatusBarController = class {
  constructor(plugin, store, coordinator, messages, onDebug) {
    this.store = store;
    this.coordinator = coordinator;
    this.messages = messages;
    this.onDebug = onDebug;
    this.presentationKey = "";
    this.statusEl = plugin.addStatusBarItem();
    this.statusEl.addClass("reading-progress-status");
    this.statusEl.setAttribute("role", "button");
    plugin.registerDomEvent(this.statusEl, "click", (event) => this.openMenu(event));
    plugin.registerDomEvent(this.statusEl, "keydown", (event) => {
      if (!shouldOpenStatusMenu(event)) return;
      event.preventDefault();
      this.openMenuAtStatus();
    });
    this.update();
  }
  canRun(action) {
    const tracker = this.coordinator.getCurrentTracker();
    return canUseReadingAction(action, {
      hasTracker: tracker !== null,
      hasBookmark: Boolean(tracker && this.store.getBookmark(tracker.file.path))
    });
  }
  update(position) {
    var _a, _b;
    const tracker = this.coordinator.getCurrentTracker();
    if (!tracker) {
      this.statusEl.setText("");
      this.statusEl.setAttribute("aria-label", "");
      this.statusEl.tabIndex = -1;
      this.statusEl.addClass("is-hidden");
      if (this.presentationKey !== "hidden") {
        this.presentationKey = "hidden";
        (_a = this.onDebug) == null ? void 0 : _a.call(this, "status.hidden", {});
      }
      return;
    }
    const bookmark = this.store.getBookmark(tracker.file.path);
    tracker.markBookmark(bookmark);
    const text = formatReadingStatus(position != null ? position : tracker.read(), bookmark, this.messages);
    this.statusEl.setText(text);
    this.statusEl.setAttribute("aria-label", text);
    this.statusEl.removeClass("is-hidden");
    this.statusEl.tabIndex = 0;
    const presentationKey = `visible:${tracker.file.path}`;
    if (this.presentationKey !== presentationKey) {
      this.presentationKey = presentationKey;
      (_b = this.onDebug) == null ? void 0 : _b.call(this, "status.visible", {
        path: tracker.file.path,
        kind: tracker.kind,
        text
      });
    }
  }
  openMenu(event) {
    const menu = this.createMenu();
    if (!menu) return;
    menu.showAtMouseEvent(event);
  }
  openMenuAtStatus() {
    const menu = this.createMenu();
    if (!menu) return;
    const rect = this.statusEl.getBoundingClientRect();
    menu.showAtPosition({ x: rect.left, y: rect.top });
  }
  createMenu() {
    if (!this.canRun("bookmark")) return null;
    const menu = new import_obsidian2.Menu();
    menu.addItem(
      (item) => item.setTitle(this.messages.menuSetBookmark).setIcon("bookmark-plus").onClick(() => this.setBookmark())
    );
    menu.addItem(
      (item) => item.setTitle(this.messages.menuGoToBookmark).setIcon("locate-fixed").setDisabled(!this.canRun("goToBookmark")).onClick(() => this.goToBookmark())
    );
    menu.addItem(
      (item) => item.setTitle(this.messages.menuRemoveBookmark).setIcon("bookmark-minus").setDisabled(!this.canRun("removeBookmark")).onClick(() => this.removeBookmark())
    );
    menu.addItem(
      (item) => item.setTitle(this.messages.menuResetProgress).setIcon("rotate-ccw").onClick(() => this.resetProgress())
    );
    return menu;
  }
  setBookmark() {
    var _a, _b;
    const tracker = this.coordinator.getCurrentTracker();
    if (!tracker) return;
    this.store.setBookmark(tracker.file.path, tracker.read());
    const bookmark = this.store.getBookmark(tracker.file.path);
    tracker.markBookmark(bookmark);
    this.update();
    this.flushStore();
    if (bookmark) new import_obsidian2.Notice(describeBookmark(
      this.messages.noticeBookmarkSaved,
      bookmark,
      this.messages
    ));
    (_b = this.onDebug) == null ? void 0 : _b.call(this, "bookmark.saved", {
      path: tracker.file.path,
      kind: (_a = bookmark == null ? void 0 : bookmark.kind) != null ? _a : tracker.kind
    });
  }
  goToBookmark() {
    var _a;
    const tracker = this.coordinator.getCurrentTracker();
    const bookmark = this.currentBookmark();
    if (!tracker || !bookmark) {
      if (tracker) new import_obsidian2.Notice(this.messages.noticeNoBookmark);
      return;
    }
    tracker.restore(bookmark);
    tracker.markBookmark(bookmark);
    this.update();
    new import_obsidian2.Notice(describeBookmark(
      this.messages.noticeBookmarkOpened,
      bookmark,
      this.messages
    ));
    (_a = this.onDebug) == null ? void 0 : _a.call(this, "bookmark.opened", { path: tracker.file.path, kind: bookmark.kind });
  }
  removeBookmark() {
    var _a;
    const tracker = this.coordinator.getCurrentTracker();
    if (!tracker) return;
    if (!this.store.getBookmark(tracker.file.path)) {
      new import_obsidian2.Notice(this.messages.noticeNoBookmark);
      return;
    }
    this.store.removeBookmark(tracker.file.path);
    tracker.clearMark();
    this.update();
    this.flushStore();
    new import_obsidian2.Notice(this.messages.noticeBookmarkRemoved);
    (_a = this.onDebug) == null ? void 0 : _a.call(this, "bookmark.removed", { path: tracker.file.path });
  }
  resetProgress() {
    var _a, _b;
    if (!this.canRun("resetProgress")) return;
    this.coordinator.resetCurrentProgress();
    this.update();
    new import_obsidian2.Notice(this.messages.noticeProgressReset);
    const tracker = this.coordinator.getCurrentTracker();
    (_b = this.onDebug) == null ? void 0 : _b.call(this, "progress.reset", { path: (_a = tracker == null ? void 0 : tracker.file.path) != null ? _a : null });
  }
  destroy() {
    var _a;
    (_a = this.onDebug) == null ? void 0 : _a.call(this, "status.destroyed", {});
    this.statusEl.remove();
  }
  currentBookmark() {
    const tracker = this.coordinator.getCurrentTracker();
    return tracker ? this.store.getBookmark(tracker.file.path) : void 0;
  }
  flushStore() {
    void this.store.flush().catch((error) => {
      console.error("\u9605\u8BFB\u8FDB\u5EA6\u4FDD\u5B58\u5931\u8D25", error);
    });
  }
};
function describeBookmark(prefix, bookmark, messages) {
  if (bookmark.kind === "pdf" && bookmark.page) {
    return `${prefix}: ${bookmark.page} ${messages.statusPageUnit}`;
  }
  if (bookmark.kind === "markdown" && bookmark.line) {
    return `${prefix}: ${bookmark.line} ${messages.statusLineUnit}`;
  }
  return prefix;
}

// src/tracker.ts
var import_obsidian3 = require("obsidian");

// src/adapters/markdown-geometry.ts
function findVisibleLine(blocks, viewportTop) {
  for (const block of blocks) {
    if (!Number.isFinite(block.line) || !Number.isFinite(block.bottom)) continue;
    if (block.bottom > viewportTop) return block.line;
  }
  return null;
}
function chooseMarkdownRestore(position, fileMtime, lastLine) {
  var _a;
  if (position.fileMtime === fileMtime) {
    return { type: "scroll", top: Math.max(0, position.scrollTop) };
  }
  const safeLastLine = Math.max(1, Math.floor(lastLine));
  const estimatedLine = Math.round(clamp(position.progress, 0, 1) * (safeLastLine - 1)) + 1;
  const savedLine = (_a = position.line) != null ? _a : estimatedLine;
  return { type: "line", line: clamp(Math.floor(savedLine), 1, safeLastLine) };
}

// src/adapters/markdown.ts
function createMarkdownTracker(leaf, view, file) {
  if (!isMarkdownViewReady(view)) return null;
  const scrollEl = findMarkdownScroller(view);
  if (!scrollEl) return null;
  const read = () => {
    const modeScroll = view.currentMode.getScroll();
    const progress = calculateProgress(scrollEl.scrollTop, scrollEl.scrollHeight, scrollEl.clientHeight);
    const totalLines = Math.max(1, view.editor.lineCount());
    return {
      kind: "markdown",
      progress,
      scrollTop: modeScroll,
      line: getMarkdownLine(view, scrollEl, modeScroll, progress, totalLines),
      totalLines,
      updatedAt: Date.now(),
      fileMtime: file.stat.mtime,
      mode: view.getMode()
    };
  };
  return {
    kind: "markdown",
    leaf,
    file,
    scrollEl,
    contentSnapshot: () => {
      var _a;
      return (_a = getMarkdownViewData(view)) != null ? _a : "";
    },
    read,
    restore: (position) => restoreMarkdownPosition(view, scrollEl, position),
    scrollTop: () => view.currentMode.applyScroll(0),
    markBookmark: (bookmark) => markMarkdownBookmark(view, scrollEl, bookmark),
    clearMark: () => clearBookmarkMarks(view.containerEl)
  };
}
function isMarkdownViewReady(view) {
  try {
    const content = getMarkdownViewData(view);
    if (content === null) return true;
    const contentLines = content.split("\n").length;
    return view.editor.lineCount() === contentLines;
  } catch (e) {
    return false;
  }
}
function getMarkdownViewData(view) {
  const compatibleView = view;
  return typeof compatibleView.getViewData === "function" ? compatibleView.getViewData() : null;
}
function findMarkdownScroller(view) {
  const selector = view.getMode() === "preview" ? ".markdown-preview-view" : ".cm-scroller";
  return view.containerEl.querySelector(selector);
}
function getMarkdownLine(view, scrollEl, modeScroll, progress, totalLines) {
  const line = view.getMode() === "preview" ? findVisiblePreviewLine(view, scrollEl) : findVisibleEditorLine(view, scrollEl);
  if (line !== null) return clamp(line, 1, totalLines);
  if (view.getMode() === "preview" && Number.isFinite(modeScroll)) {
    return clamp(Math.floor(modeScroll) + 1, 1, totalLines);
  }
  return Math.round(progress * (totalLines - 1)) + 1;
}
function findVisiblePreviewLine(view, scrollEl) {
  const sections = currentPreviewSections(view);
  const blocks = (sections.length > 0 ? sections : currentPreviewBlocks(scrollEl).map((element) => {
    var _a;
    return {
      line: Number.parseInt((_a = element.dataset.line) != null ? _a : "", 10),
      element
    };
  })).map((element) => {
    const rect = element.element.getBoundingClientRect();
    return Number.isFinite(element.line) ? { line: element.line + 1, top: rect.top, bottom: rect.bottom } : null;
  }).filter((block) => block !== null);
  return findVisibleLine(blocks, scrollEl.getBoundingClientRect().top);
}
function findVisibleEditorLine(view, scrollEl) {
  const cm = view.editor.cm;
  if (!cm) return null;
  const blocks = Array.from(scrollEl.querySelectorAll(".cm-line")).map((element) => {
    try {
      const rect = element.getBoundingClientRect();
      return {
        line: cm.state.doc.lineAt(cm.posAtDOM(element)).number,
        top: rect.top,
        bottom: rect.bottom
      };
    } catch (e) {
      return null;
    }
  }).filter((block) => block !== null);
  return findVisibleLine(blocks, scrollEl.getBoundingClientRect().top);
}
function restoreMarkdownPosition(view, scrollEl, position) {
  var _a, _b, _c;
  const target = chooseMarkdownRestore(
    position,
    (_b = (_a = view.file) == null ? void 0 : _a.stat.mtime) != null ? _b : position.fileMtime,
    view.editor.lastLine() + 1
  );
  if (target.type === "scroll") {
    view.currentMode.applyScroll(target.top);
    return;
  }
  if (view.getMode() !== "preview") {
    const line = target.line - 1;
    view.editor.scrollIntoView(
      { from: { line, ch: 0 }, to: { line, ch: 0 } },
      true
    );
    return;
  }
  (_c = findPreviewBlock(view, scrollEl, target.line)) == null ? void 0 : _c.scrollIntoView({ block: "center", behavior: "auto" });
}
function findPreviewBlock(view, scrollEl, oneBasedLine) {
  var _a, _b;
  const targetLine = oneBasedLine - 1;
  const sections = currentPreviewSections(view);
  if (sections.length > 0) {
    return (_b = (_a = sections.reduce((nearest, section) => {
      if (section.line > targetLine) return nearest;
      return !nearest || section.line > nearest.line ? section : nearest;
    }, null)) == null ? void 0 : _a.element) != null ? _b : null;
  }
  const blocks = currentPreviewBlocks(scrollEl);
  const exact = blocks.find((block) => Number(block.dataset.line) === targetLine);
  if (exact) return exact;
  return blocks.reduce((nearest, block) => {
    const line = Number(block.dataset.line);
    if (!Number.isFinite(line) || line > targetLine) return nearest;
    if (!nearest || Number(nearest.dataset.line) < line) return block;
    return nearest;
  }, null);
}
function currentPreviewSections(view) {
  var _a, _b, _c;
  const sections = (_b = (_a = view.currentMode.renderer) == null ? void 0 : _a.sections) != null ? _b : [];
  const positionedSections = [];
  for (const section of sections) {
    const line = (_c = section.start) == null ? void 0 : _c.line;
    if (!Number.isFinite(line) || !section.el) continue;
    positionedSections.push({ line, element: section.el });
  }
  return positionedSections;
}
function currentPreviewBlocks(scrollEl) {
  return Array.from(scrollEl.querySelectorAll("[data-line]")).filter((element) => element.closest(".markdown-preview-view") === scrollEl);
}
function markMarkdownBookmark(view, scrollEl, bookmark) {
  var _a;
  clearBookmarkMarks(view.containerEl);
  const line = bookmark == null ? void 0 : bookmark.line;
  if (!line) return;
  if (view.getMode() === "preview") {
    (_a = findPreviewBlock(view, scrollEl, line)) == null ? void 0 : _a.classList.add("reading-bookmark-target");
    return;
  }
  const gutter = Array.from(
    view.containerEl.querySelectorAll(".cm-lineNumbers .cm-gutterElement")
  ).find((element) => {
    var _a2;
    return ((_a2 = element.textContent) == null ? void 0 : _a2.trim()) === String(line);
  });
  gutter == null ? void 0 : gutter.classList.add("reading-bookmark-gutter");
}
function clearBookmarkMarks(root) {
  root.querySelectorAll(".reading-bookmark-target, .reading-bookmark-gutter").forEach((element) => element.classList.remove("reading-bookmark-target", "reading-bookmark-gutter"));
}

// src/adapters/pdf-geometry.ts
function findCurrentPdfPage(pages, viewportTop) {
  var _a;
  const validPages = pages.filter(isValidPageBox);
  if (validPages.length === 0 || !Number.isFinite(viewportTop)) return null;
  const current = (_a = validPages.find((page) => coversViewportTop(page, viewportTop))) != null ? _a : validPages.reduce((best, page) => {
    const bestDistance = distanceToViewportTop(best, viewportTop);
    const distance = distanceToViewportTop(page, viewportTop);
    return distance < bestDistance ? page : best;
  });
  return {
    page: current.page,
    totalPages: Math.max(...validPages.map((page) => page.page)),
    pageOffset: clamp((viewportTop - current.top) / Math.max(1, current.height), 0, 1)
  };
}
function choosePdfRestore(position, _fileMtime, pages) {
  var _a, _b;
  const page = Math.floor((_a = position.page) != null ? _a : 0);
  if (page >= 1 && pages.has(page)) {
    return { type: "page", page, pageOffset: clamp((_b = position.pageOffset) != null ? _b : 0, 0, 1) };
  }
  return { type: "scroll", top: Math.max(0, position.scrollTop) };
}
function isValidPageBox(page) {
  return Number.isInteger(page.page) && page.page >= 1 && Number.isFinite(page.top) && Number.isFinite(page.bottom) && Number.isFinite(page.height) && page.height > 0;
}
function distanceToViewportTop(page, viewportTop) {
  if (coversViewportTop(page, viewportTop)) return 0;
  return page.bottom <= viewportTop ? viewportTop - page.bottom : page.top - viewportTop;
}
function coversViewportTop(page, viewportTop) {
  return page.top <= viewportTop && page.bottom > viewportTop;
}

// src/adapters/pdf.ts
var PDF_SCROLL_SELECTOR = ".pdf-viewer-container";
var PDF_PAGE_SELECTOR = ".page[data-page-number]";
function createPdfTracker(leaf, file) {
  const root = leaf.view.containerEl;
  const scrollEl = root.querySelector(PDF_SCROLL_SELECTOR);
  if (!scrollEl || pdfPages(scrollEl).length === 0) return null;
  return {
    kind: "pdf",
    leaf,
    file,
    scrollEl,
    read: () => readPdfPosition(scrollEl, file),
    restore: (position) => restorePdfPosition(scrollEl, position, file.stat.mtime),
    scrollTop: () => scrollEl.scrollTo({ top: 0, behavior: "auto" }),
    markBookmark: (bookmark) => markPdfBookmark(scrollEl, bookmark == null ? void 0 : bookmark.page),
    clearMark: () => clearBookmarkMarks2(root)
  };
}
function readPdfPosition(scrollEl, file) {
  const visible = findCurrentPdfPage(pdfPageBoxes(scrollEl), scrollEl.getBoundingClientRect().top);
  return {
    kind: "pdf",
    progress: calculateProgress(scrollEl.scrollTop, scrollEl.scrollHeight, scrollEl.clientHeight),
    scrollTop: scrollEl.scrollTop,
    page: visible == null ? void 0 : visible.page,
    totalPages: visible == null ? void 0 : visible.totalPages,
    pageOffset: visible == null ? void 0 : visible.pageOffset,
    updatedAt: Date.now(),
    fileMtime: file.stat.mtime
  };
}
function restorePdfPosition(scrollEl, position, fileMtime) {
  const pages = pdfPages(scrollEl);
  const target = choosePdfRestore(position, fileMtime, new Set(pages.map(({ page: page2 }) => page2)));
  if (target.type === "scroll") {
    scrollEl.scrollTo({ top: target.top, behavior: "auto" });
    return;
  }
  const page = pages.find((candidate) => candidate.page === target.page);
  if (!page) {
    scrollEl.scrollTo({ top: Math.max(0, position.scrollTop), behavior: "auto" });
    return;
  }
  const pageRect = page.element.getBoundingClientRect();
  const scrollRect = scrollEl.getBoundingClientRect();
  const targetTop = scrollEl.scrollTop + pageRect.top - scrollRect.top + pageRect.height * target.pageOffset;
  scrollEl.scrollTo({ top: targetTop, behavior: "auto" });
}
function markPdfBookmark(scrollEl, pageNumber) {
  clearBookmarkMarks2(scrollEl);
  const page = pdfPages(scrollEl).find((candidate) => candidate.page === Math.floor(pageNumber != null ? pageNumber : 0));
  page == null ? void 0 : page.element.classList.add("reading-bookmark-page");
}
function clearBookmarkMarks2(root) {
  root.querySelectorAll(".reading-bookmark-page").forEach((element) => element.classList.remove("reading-bookmark-page"));
}
function pdfPages(scrollEl) {
  return Array.from(scrollEl.querySelectorAll(PDF_PAGE_SELECTOR)).map((element) => ({ element, page: readPdfPageNumber(element.dataset.pageNumber) })).filter((page) => page.page !== null);
}
function readPdfPageNumber(value) {
  if (value === void 0 || !/^[1-9]\d*$/.test(value)) return null;
  const page = Number(value);
  return Number.isSafeInteger(page) ? page : null;
}
function pdfPageBoxes(scrollEl) {
  return pdfPages(scrollEl).map(({ element, page }) => {
    const rect = element.getBoundingClientRect();
    return { page, top: rect.top, bottom: rect.bottom, height: rect.height };
  });
}

// src/tracker.ts
function createTrackedView(leaf) {
  const view = leaf.view;
  const file = "file" in view && view.file instanceof import_obsidian3.TFile ? view.file : null;
  if (!file) return null;
  if (view instanceof import_obsidian3.MarkdownView) return createMarkdownTracker(leaf, view, file);
  if (file.extension.toLowerCase() === "pdf" && view.getViewType() === "pdf") {
    return createPdfTracker(leaf, file);
  }
  return null;
}

// src/unload-cleanup.ts
async function cleanupReadingProgressPlugin(cleanup) {
  const failures = [];
  try {
    await cleanup.stopCoordinator();
  } catch (error) {
    failures.push({ phase: "\u534F\u8C03\u5668", error });
  } finally {
    try {
      cleanup.destroyStatusBar();
    } catch (error) {
      failures.push({ phase: "\u72B6\u6001\u680F", error });
    } finally {
      try {
        await cleanup.destroyStore();
      } catch (error) {
        failures.push({ phase: "\u5B58\u50A8", error });
      }
    }
  }
  return failures;
}

// src/workspace-policy.ts
function detectDeepLink(viewState) {
  return hasSubpath(viewState.state) || hasSubpath(viewState.eState) || hasRecognizableFragment(viewState.state) || hasRecognizableFragment(viewState.eState) || hasNamedTarget(viewState.state) || hasNamedTarget(viewState.eState);
}
function selectReusableLeaf(currentLeafId, path, leaves) {
  var _a, _b;
  return (_b = (_a = leaves.find((leaf) => leaf.id !== currentLeafId && leaf.path === path && !leaf.detached)) == null ? void 0 : _a.id) != null ? _b : null;
}
function hasSubpath(state) {
  if (!state || !("subpath" in state)) return false;
  const subpath = state.subpath;
  if (typeof subpath === "string") return subpath.trim().length > 0;
  return subpath !== null && subpath !== void 0;
}
function hasRecognizableFragment(state) {
  if (!state) return false;
  for (const value of Object.values(state)) {
    if (typeof value !== "string") continue;
    if (/#page=\d+(?:&|$)/i.test(value)) return true;
    if (/#[^#\s]+$/.test(value)) return true;
  }
  return false;
}
function hasNamedTarget(state) {
  if (!state) return false;
  for (const [key, value] of Object.entries(state)) {
    if (!/^(?:heading|block|blockId)$/i.test(key)) continue;
    if (typeof value === "string") return value.trim().length > 0;
    return value !== null && value !== void 0;
  }
  return false;
}

// src/workspace-coordinator.ts
var ATTACH_RETRIES = 30;
var ATTACH_RETRY_DELAY_MS = 100;
var PDF_USER_SCROLL_EVENTS = ["wheel", "pointerdown", "touchstart"];
var PDF_RESTORE_STABLE_MS = 5e3;
var PDF_RESTORE_DEADLINE_MS = 12e3;
var PDF_RESTORE_RECHECK_MS = 250;
var PDF_RESTORE_MAX_APPLIES = 8;
var PDF_PAGE_OFFSET_TOLERANCE = 0.1;
var WorkspaceCoordinator = class {
  constructor(app, store, createTracker, options = {}) {
    this.app = app;
    this.store = store;
    this.createTracker = createTracker;
    this.options = options;
    this.tracker = null;
    this.attachGeneration = 0;
    this.retryTimer = null;
    this.isHandlingSynchronousReuse = false;
    this.reuseOperationToken = 0;
    this.pendingDeepLinkReuse = null;
    this.pdfRestoreToken = 0;
    this.pendingPdfRestore = null;
    this.started = false;
    this.stopped = false;
    this.eventCleanups = [];
    this.detachedLeaves = /* @__PURE__ */ new WeakSet();
    this.deletedPaths = /* @__PURE__ */ new Set();
    this.openedPathByLeaf = /* @__PURE__ */ new WeakMap();
    this.leafIds = /* @__PURE__ */ new WeakMap();
    this.nextLeafId = 1;
    this.scrollFrame = null;
    this.onScrollBound = () => this.onScroll();
    this.onPdfUserScrollIntentBound = () => this.onPdfUserScrollIntent();
    this.onBlurBound = () => this.captureCurrent(true);
    this.onBeforeUnloadBound = () => this.captureCurrent(true);
    var _a, _b;
    this.windowTarget = options.windowTarget === void 0 ? typeof window === "undefined" ? null : window : options.windowTarget;
    this.requestAnimationFrame = (_a = options.requestAnimationFrame) != null ? _a : typeof window === "undefined" || typeof window.requestAnimationFrame !== "function" ? null : (callback) => window.requestAnimationFrame(callback);
    this.cancelAnimationFrame = (_b = options.cancelAnimationFrame) != null ? _b : typeof window === "undefined" || typeof window.cancelAnimationFrame !== "function" ? null : (handle) => window.cancelAnimationFrame(handle);
  }
  start() {
    var _a, _b;
    if (this.started) return;
    this.started = true;
    this.stopped = false;
    this.debug("coordinator.started", this.workspaceSnapshot());
    this.registerWorkspaceEvent(
      this.app.workspace.on("active-leaf-change", (leaf) => {
        var _a2;
        if (this.isHandlingSynchronousReuse) return;
        if (leaf && leaf === ((_a2 = this.pendingDeepLinkReuse) == null ? void 0 : _a2.reusableLeaf)) return;
        this.debug("workspace.active-leaf-change", {
          leaf: this.describeLeaf(leaf),
          ...this.workspaceSnapshot()
        });
        this.scheduleAttach(leaf && this.isSupportedLeaf(leaf) ? leaf : void 0);
      })
    );
    this.registerWorkspaceEvent(
      this.app.workspace.on("file-open", (file) => {
        var _a2;
        this.debug("workspace.file-open", {
          path: (_a2 = file == null ? void 0 : file.path) != null ? _a2 : null,
          ...this.workspaceSnapshot()
        });
        this.scheduleAttachForFile(file);
      })
    );
    this.registerWorkspaceEvent(
      this.app.workspace.on("layout-change", () => {
        if (this.isHandlingSynchronousReuse || this.isExpectedReuseWorkspaceEvent()) return;
        this.debug("workspace.layout-change", this.workspaceSnapshot());
        this.scheduleAttach();
      })
    );
    this.registerVaultEvent(
      this.app.vault.on("rename", (file, oldPath) => this.onRename(file, oldPath))
    );
    this.registerVaultEvent(
      this.app.vault.on("delete", (file) => this.onDelete(file))
    );
    (_a = this.windowTarget) == null ? void 0 : _a.addEventListener("blur", this.onBlurBound);
    (_b = this.windowTarget) == null ? void 0 : _b.addEventListener("beforeunload", this.onBeforeUnloadBound);
  }
  scheduleAttach(leaf) {
    var _a, _b;
    if (this.stopped) return;
    this.invalidateDeepLinkReuse();
    const targetLeaf = leaf != null ? leaf : this.app.workspace.getMostRecentLeaf();
    this.debug("schedule.attach", {
      requestedLeaf: this.describeLeaf(leaf != null ? leaf : null),
      targetLeaf: this.describeLeaf(targetLeaf),
      currentTracker: this.describeTracker(this.tracker),
      pendingPdfRestore: (_b = (_a = this.pendingPdfRestore) == null ? void 0 : _a.path) != null ? _b : null,
      ...this.workspaceSnapshot()
    });
    const keepPendingPdfRestore = this.shouldKeepPendingPdfRestore(targetLeaf);
    if (this.pendingPdfRestore) {
      this.flushStore();
      if (!keepPendingPdfRestore) this.cancelPendingPdfRestore();
    } else {
      this.captureCurrent(true);
    }
    this.cancelRetry();
    const generation = ++this.attachGeneration;
    if (keepPendingPdfRestore && this.pendingPdfRestore) {
      this.pendingPdfRestore.generation = generation;
      this.armPendingPdfStability(this.pendingPdfRestore);
    }
    if (!targetLeaf || this.detachedLeaves.has(targetLeaf)) {
      this.detachTracker();
      return;
    }
    const path = this.getLeafPath(targetLeaf);
    if (path && this.deletedPaths.has(path)) {
      this.detachTracker();
      return;
    }
    if (path && this.isSupportedLeaf(targetLeaf) && this.store.getData().settings.reuseOpenTabs) {
      const reusableLeaf = this.findReusableLeaf(targetLeaf, path);
      if (reusableLeaf) {
        const context = this.getOpenContext(targetLeaf);
        this.reuseLeaf(targetLeaf, reusableLeaf, path, generation, context);
        return;
      }
    }
    this.detachTracker();
    this.tryAttach(targetLeaf, generation, 0, true);
  }
  captureCurrent(immediate, position) {
    if (immediate) this.cancelScheduledScroll();
    const tracker = this.tracker;
    if (!tracker) return;
    if (!this.isLeafInWorkspace(tracker.leaf)) {
      if (immediate) this.flushStore();
      return;
    }
    const leafPath = this.getLeafPath(tracker.leaf);
    if (leafPath && leafPath !== tracker.file.path) {
      if (immediate) this.flushStore();
      return;
    }
    if (this.matchesPendingPdfRestore(tracker)) {
      if (immediate) this.flushStore();
      return;
    }
    const path = leafPath != null ? leafPath : tracker.file.path;
    if (this.deletedPaths.has(path) || this.deletedPaths.has(tracker.file.path)) return;
    this.store.savePosition(path, position != null ? position : tracker.read());
    if (immediate) this.flushStore();
  }
  resetCurrentProgress() {
    var _a, _b, _c;
    const tracker = this.tracker;
    if (!tracker) return;
    const path = (_a = this.getLeafPath(tracker.leaf)) != null ? _a : tracker.file.path;
    if (this.deletedPaths.has(path)) return;
    this.cancelPendingPdfRestore();
    tracker.scrollTop();
    this.store.resetPosition(path);
    (_c = (_b = this.options).onTrackerUpdate) == null ? void 0 : _c.call(_b, tracker);
    this.flushStore();
  }
  getCurrentTracker() {
    return this.tracker;
  }
  async stop() {
    var _a, _b;
    if (this.stopped) return;
    this.debug("coordinator.stopping", {
      currentTracker: this.describeTracker(this.tracker)
    });
    this.captureCurrent(false);
    this.stopped = true;
    this.started = false;
    this.invalidateDeepLinkReuse();
    this.cancelPendingPdfRestore();
    this.attachGeneration += 1;
    this.cancelRetry();
    this.detachTracker();
    for (const cleanup of this.eventCleanups.splice(0)) cleanup();
    (_a = this.windowTarget) == null ? void 0 : _a.removeEventListener("blur", this.onBlurBound);
    (_b = this.windowTarget) == null ? void 0 : _b.removeEventListener("beforeunload", this.onBeforeUnloadBound);
    await this.store.flush();
    this.debug("coordinator.stopped");
  }
  tryAttach(leaf, generation, attempt, consumeOpen) {
    var _a, _b;
    if (this.stopped || generation !== this.attachGeneration || this.detachedLeaves.has(leaf) || !this.isLeafInWorkspace(leaf)) {
      return;
    }
    const tracker = this.createTracker(leaf);
    if (!tracker) {
      if (attempt === 0 || attempt === ATTACH_RETRIES) {
        this.debug("tracker.unavailable", {
          attempt,
          leaf: this.describeLeaf(leaf)
        });
      }
      if (attempt < ATTACH_RETRIES && this.isSupportedLeaf(leaf)) {
        this.retryTimer = setPluginTimeout(() => {
          this.retryTimer = null;
          this.tryAttach(leaf, generation, attempt + 1, consumeOpen);
        }, ATTACH_RETRY_DELAY_MS);
      } else {
        (_b = (_a = this.options).onTrackerChange) == null ? void 0 : _b.call(_a, null);
      }
      return;
    }
    const path = tracker.file.path;
    this.debug("tracker.created", {
      attempt,
      path,
      kind: tracker.kind,
      leaf: this.describeLeaf(leaf)
    });
    if (this.deletedPaths.has(path)) return;
    const isNewOpen = consumeOpen && this.openedPathByLeaf.get(leaf) !== path;
    if (isNewOpen && tracker.kind === "markdown" && tracker.contentSnapshot && this.options.readFile) {
      void this.attachMarkdownWhenContentReady(leaf, tracker, generation, attempt, consumeOpen);
      return;
    }
    this.finishAttach(tracker, generation, consumeOpen, isNewOpen);
  }
  async attachMarkdownWhenContentReady(leaf, tracker, generation, attempt, consumeOpen) {
    var _a, _b, _c, _d, _e, _f;
    let expectedContent;
    try {
      expectedContent = (_c = await ((_b = (_a = this.options).readFile) == null ? void 0 : _b.call(_a, tracker.file))) != null ? _c : "";
    } catch (error) {
      this.debug("tracker.content-read-failed", {
        attempt,
        path: tracker.file.path,
        error: error instanceof Error ? error.message : String(error)
      });
      this.retryAttach(leaf, generation, attempt, consumeOpen);
      return;
    }
    if (this.stopped || generation !== this.attachGeneration || this.detachedLeaves.has(leaf) || !this.isLeafInWorkspace(leaf)) {
      return;
    }
    const latest = this.createTracker(leaf);
    const actualContent = (latest == null ? void 0 : latest.kind) === "markdown" ? (_d = latest.contentSnapshot) == null ? void 0 : _d.call(latest) : void 0;
    if (!latest || latest.kind !== "markdown" || latest.file.path !== tracker.file.path || actualContent !== expectedContent) {
      this.debug("tracker.content-not-ready", {
        attempt,
        path: tracker.file.path,
        currentPath: (_e = latest == null ? void 0 : latest.file.path) != null ? _e : null,
        expectedLength: expectedContent.length,
        actualLength: (_f = actualContent == null ? void 0 : actualContent.length) != null ? _f : null
      });
      this.retryAttach(leaf, generation, attempt, consumeOpen);
      return;
    }
    this.debug("tracker.content-ready", {
      attempt,
      path: latest.file.path,
      contentLength: actualContent.length
    });
    this.finishAttach(latest, generation, consumeOpen, true);
  }
  retryAttach(leaf, generation, attempt, consumeOpen) {
    var _a, _b;
    if (attempt < ATTACH_RETRIES && this.isSupportedLeaf(leaf)) {
      this.retryTimer = setPluginTimeout(() => {
        this.retryTimer = null;
        this.tryAttach(leaf, generation, attempt + 1, consumeOpen);
      }, ATTACH_RETRY_DELAY_MS);
      return;
    }
    (_b = (_a = this.options).onTrackerChange) == null ? void 0 : _b.call(_a, null);
  }
  finishAttach(tracker, generation, consumeOpen, isNewOpen) {
    const leaf = tracker.leaf;
    const path = tracker.file.path;
    if (this.stopped || generation !== this.attachGeneration || this.detachedLeaves.has(leaf) || !this.isLeafInWorkspace(leaf) || this.getLeafPath(leaf) !== path) {
      return;
    }
    if (isNewOpen) {
      const decision = this.getRestoreDecision(path, this.getOpenContext(leaf));
      this.debug("restore.decision", {
        path,
        kind: tracker.kind,
        decision: decision.type,
        savedProgress: decision.type === "restore" ? decision.position.progress : null
      });
      if (decision.type === "restore" && decision.position.kind === "pdf" && tracker.kind === "pdf") {
        if (!isPdfNativePageJump(tracker.read(), decision.position)) {
          this.beginPendingPdfRestore(leaf, path, decision.position, generation, tracker);
          this.replayPendingPdfRestore(tracker, generation);
        }
      } else {
        this.applyRestoreDecision(tracker, decision);
      }
      this.openedPathByLeaf.set(leaf, path);
    } else if (!consumeOpen) {
      this.openedPathByLeaf.set(leaf, path);
    }
    if (!isNewOpen) this.replayPendingPdfRestore(tracker, generation);
    this.mountTracker(tracker);
  }
  getOpenContext(leaf) {
    return {
      state: leaf.getViewState().state,
      eState: leaf.getEphemeralState()
    };
  }
  getRestoreDecision(path, context) {
    return this.store.consumeOpen(path, detectDeepLink(context));
  }
  applyRestoreDecision(tracker, decision) {
    if (decision.type === "top") {
      tracker.scrollTop();
      this.store.savePosition(tracker.file.path, tracker.read());
      return;
    }
    if (decision.type === "restore" && decision.position.kind === tracker.kind) {
      tracker.restore(decision.position);
    }
  }
  reuseLeaf(duplicateLeaf, reusableLeaf, path, generation, context) {
    if (detectDeepLink(context)) {
      void this.reuseLeafWithDeepLink(
        duplicateLeaf,
        reusableLeaf,
        path,
        generation,
        context
      );
      return;
    }
    this.runSynchronousReuse(() => {
      this.app.workspace.setActiveLeaf(reusableLeaf, { focus: true });
      this.tryDetachDuplicate(duplicateLeaf, reusableLeaf, path);
    });
    this.attachReusableLeaf(reusableLeaf, path, generation);
  }
  async reuseLeafWithDeepLink(duplicateLeaf, reusableLeaf, path, generation, context) {
    var _a;
    const token = ++this.reuseOperationToken;
    this.pendingDeepLinkReuse = { token, reusableLeaf, path };
    try {
      try {
        const transfer = this.runSynchronousReuse(() => {
          this.app.workspace.setActiveLeaf(reusableLeaf, { focus: true });
          return reusableLeaf.setViewState(duplicateLeaf.getViewState(), context.eState);
        });
        await transfer;
      } catch (error) {
        console.error("\u9605\u8BFB\u76EE\u6807\u8F6C\u79FB\u5931\u8D25", error);
        if (this.isDeepLinkReuseCurrent(token, generation) && this.isLeafInWorkspace(duplicateLeaf)) {
          this.pendingDeepLinkReuse = null;
          this.runSynchronousReuse(() => {
            this.app.workspace.setActiveLeaf(duplicateLeaf, { focus: true });
            this.detachTracker();
            this.tryAttach(duplicateLeaf, generation, 0, true);
          });
        }
        return;
      }
      if (!this.isDeepLinkReuseCurrent(token, generation)) return;
      this.pendingDeepLinkReuse = null;
      this.store.consumeOpen(path, true);
      this.runSynchronousReuse(() => {
        this.tryDetachDuplicate(duplicateLeaf, reusableLeaf, path);
        this.detachTracker();
        this.tryAttach(reusableLeaf, generation, 0, false);
      });
    } finally {
      if (((_a = this.pendingDeepLinkReuse) == null ? void 0 : _a.token) === token) {
        this.pendingDeepLinkReuse = null;
      }
    }
  }
  isDeepLinkReuseCurrent(token, generation) {
    const pending = this.pendingDeepLinkReuse;
    return !this.stopped && (pending == null ? void 0 : pending.token) === token && generation === this.attachGeneration && this.app.workspace.getMostRecentLeaf() === pending.reusableLeaf && this.isLeafInWorkspace(pending.reusableLeaf);
  }
  isExpectedReuseWorkspaceEvent(file) {
    const pending = this.pendingDeepLinkReuse;
    if (!pending || this.app.workspace.getMostRecentLeaf() !== pending.reusableLeaf) {
      return false;
    }
    return !file || file.path === pending.path;
  }
  invalidateDeepLinkReuse() {
    this.reuseOperationToken += 1;
    this.pendingDeepLinkReuse = null;
  }
  runSynchronousReuse(action) {
    const previous = this.isHandlingSynchronousReuse;
    this.isHandlingSynchronousReuse = true;
    try {
      return action();
    } finally {
      this.isHandlingSynchronousReuse = previous;
    }
  }
  attachReusableLeaf(reusableLeaf, path, generation) {
    var _a, _b, _c, _d, _e;
    if (((_a = this.tracker) == null ? void 0 : _a.leaf) === reusableLeaf && this.tracker.file.path === path) {
      (_c = (_b = this.options).onTrackerChange) == null ? void 0 : _c.call(_b, this.tracker);
      (_e = (_d = this.options).onTrackerUpdate) == null ? void 0 : _e.call(_d, this.tracker);
      return;
    }
    this.detachTracker();
    this.tryAttach(reusableLeaf, generation, 0, false);
  }
  tryDetachDuplicate(duplicateLeaf, reusableLeaf, path) {
    if (duplicateLeaf === reusableLeaf || this.detachedLeaves.has(duplicateLeaf) || !this.isLeafInWorkspace(duplicateLeaf) || this.getLeafPath(duplicateLeaf) !== path) {
      return false;
    }
    try {
      duplicateLeaf.detach();
      this.detachedLeaves.add(duplicateLeaf);
      return true;
    } catch (error) {
      console.error("\u91CD\u590D\u6807\u7B7E\u9875\u5173\u95ED\u5931\u8D25", error);
      return false;
    }
  }
  findReusableLeaf(currentLeaf, path) {
    var _a;
    const candidates = /* @__PURE__ */ new Map();
    const policyCandidates = [];
    this.app.workspace.iterateRootLeaves((leaf) => {
      if (!this.isSupportedLeaf(leaf)) return;
      const id = this.getLeafId(leaf);
      candidates.set(id, leaf);
      policyCandidates.push({
        id,
        path: this.getLeafPath(leaf),
        detached: this.detachedLeaves.has(leaf)
      });
    });
    const selectedId = selectReusableLeaf(this.getLeafId(currentLeaf), path, policyCandidates);
    return selectedId ? (_a = candidates.get(selectedId)) != null ? _a : null : null;
  }
  getLeafId(leaf) {
    const existing = this.leafIds.get(leaf);
    if (existing) return existing;
    const id = `reading-progress-leaf-${this.nextLeafId++}`;
    this.leafIds.set(leaf, id);
    return id;
  }
  getLeafPath(leaf) {
    var _a;
    const view = leaf.view;
    return typeof ((_a = view.file) == null ? void 0 : _a.path) === "string" ? view.file.path : null;
  }
  scheduleAttachForFile(file) {
    if (this.isHandlingSynchronousReuse || this.isExpectedReuseWorkspaceEvent(file)) {
      return;
    }
    if (file) this.deletedPaths.delete(file.path);
    const leaf = this.app.workspace.getMostRecentLeaf();
    if (!leaf) {
      this.scheduleAttach(null);
      return;
    }
    if (!file || this.getLeafPath(leaf) === file.path) this.scheduleAttach(leaf);
  }
  onScroll() {
    if (!this.requestAnimationFrame) {
      this.processScroll();
      return;
    }
    if (this.scrollFrame !== null) return;
    this.scrollFrame = this.requestAnimationFrame(() => {
      this.scrollFrame = null;
      this.processScroll();
    });
  }
  processScroll() {
    var _a, _b, _c, _d, _e, _f, _g, _h, _i, _j, _k;
    const tracker = this.tracker;
    if (!tracker) return;
    const path = (_a = this.getLeafPath(tracker.leaf)) != null ? _a : tracker.file.path;
    if (this.deletedPaths.has(path)) return;
    if (this.matchesPendingPdfRestore(tracker)) {
      const pending = this.pendingPdfRestore;
      const currentPosition2 = tracker.read();
      if (pending && !this.isPendingPdfRestoreContextValid(pending)) {
        this.releasePendingPdfRestore(pending);
        const activeTracker = (_b = this.tracker) != null ? _b : tracker;
        const activePosition = activeTracker === tracker ? currentPosition2 : activeTracker.read();
        this.captureCurrent(false, activePosition);
        (_d = (_c = this.options).onTrackerUpdate) == null ? void 0 : _d.call(_c, activeTracker, activePosition);
        return;
      }
      if (pending && isPdfNativePageJump(currentPosition2, pending.position)) {
        this.releasePendingPdfRestore(pending);
        const activeTracker = (_e = this.tracker) != null ? _e : tracker;
        const activePosition = activeTracker === tracker ? currentPosition2 : activeTracker.read();
        this.captureCurrent(false, activePosition);
        (_g = (_f = this.options).onTrackerUpdate) == null ? void 0 : _g.call(_f, activeTracker, activePosition);
        return;
      }
      if (pending && !isPdfRestoreTarget(currentPosition2, pending.position)) {
        this.replayPendingPdfRestore(tracker, pending.generation);
      }
      (_i = (_h = this.options).onTrackerUpdate) == null ? void 0 : _i.call(_h, tracker, currentPosition2);
      return;
    }
    const currentPosition = tracker.read();
    this.captureCurrent(false, currentPosition);
    (_k = (_j = this.options).onTrackerUpdate) == null ? void 0 : _k.call(_j, tracker, currentPosition);
  }
  onPdfUserScrollIntent() {
    var _a;
    const pending = this.pendingPdfRestore;
    if (!pending) return;
    const latestTracker = this.createTracker(pending.leaf);
    if (latestTracker && latestTracker.kind === "pdf" && latestTracker.file.path === pending.path && ((_a = this.tracker) == null ? void 0 : _a.scrollEl) !== latestTracker.scrollEl) {
      this.detachTracker();
      this.mountTracker(latestTracker);
    }
    this.cancelPendingPdfRestore();
  }
  beginPendingPdfRestore(leaf, path, position, generation, tracker) {
    const token = ++this.pdfRestoreToken;
    const pending = {
      token,
      generation,
      leaf,
      path,
      position: { ...position },
      deadlineAt: Date.now() + PDF_RESTORE_DEADLINE_MS,
      applyCount: 0,
      timer: null,
      deadlineTimer: null,
      intentTarget: null
    };
    this.pendingPdfRestore = pending;
    this.refreshPendingPdfIntentTarget(pending, tracker.scrollEl);
    pending.deadlineTimer = setPluginTimeout(() => {
      var _a;
      if (((_a = this.pendingPdfRestore) == null ? void 0 : _a.token) === token) this.releasePendingPdfRestore(pending);
    }, PDF_RESTORE_DEADLINE_MS);
  }
  replayPendingPdfRestore(tracker, generation) {
    const pending = this.pendingPdfRestore;
    if (!pending || pending.generation !== generation || pending.leaf !== tracker.leaf || pending.path !== tracker.file.path || tracker.kind !== "pdf") {
      return;
    }
    if (!this.isPendingPdfRestoreContextValid(pending)) {
      this.releasePendingPdfRestore(pending);
      return;
    }
    if (pending.applyCount >= PDF_RESTORE_MAX_APPLIES) return;
    this.refreshPendingPdfIntentTarget(pending, tracker.scrollEl);
    tracker.restore(pending.position);
    pending.applyCount += 1;
    this.armPendingPdfStability(pending);
  }
  armPendingPdfStability(pending, requestedDelay = PDF_RESTORE_STABLE_MS) {
    if (pending.timer !== null) clearPluginTimeout(pending.timer);
    const remaining = pending.deadlineAt - Date.now();
    if (remaining <= 0) {
      this.releasePendingPdfRestore(pending);
      return;
    }
    const token = pending.token;
    const generation = pending.generation;
    pending.timer = setPluginTimeout(() => {
      var _a;
      if (((_a = this.pendingPdfRestore) == null ? void 0 : _a.token) !== token) return;
      pending.timer = null;
      if (pending.generation !== generation) {
        this.armPendingPdfStability(pending);
        return;
      }
      this.verifyPendingPdfStability(pending);
    }, Math.min(requestedDelay, remaining));
  }
  verifyPendingPdfStability(pending) {
    if (this.pendingPdfRestore !== pending || !this.isPendingPdfRestoreContextValid(pending)) {
      this.releasePendingPdfRestore(pending);
      return;
    }
    const latestTracker = this.createTracker(pending.leaf);
    if (!latestTracker) {
      this.armPendingPdfStability(pending, PDF_RESTORE_RECHECK_MS);
      return;
    }
    if (latestTracker.kind !== "pdf" || latestTracker.file.path !== pending.path) {
      this.cancelPendingPdfRestore();
      return;
    }
    const current = this.tracker;
    if (!current || current.leaf !== pending.leaf || current.scrollEl !== latestTracker.scrollEl) {
      if (isPdfNativePageJump(latestTracker.read(), pending.position)) {
        this.releasePendingPdfRestore(pending);
        return;
      }
      this.detachTracker();
      this.replayPendingPdfRestore(latestTracker, pending.generation);
      this.mountTracker(latestTracker);
      if (pending.applyCount >= PDF_RESTORE_MAX_APPLIES) {
        this.armPendingPdfStability(pending);
      }
      return;
    }
    if (isPdfRestoreTarget(current.read(), pending.position)) {
      this.cancelPendingPdfRestore();
      return;
    }
    if (pending.applyCount < PDF_RESTORE_MAX_APPLIES) {
      this.replayPendingPdfRestore(current, pending.generation);
    } else {
      this.armPendingPdfStability(pending);
    }
  }
  matchesPendingPdfRestore(tracker) {
    const pending = this.pendingPdfRestore;
    if (!pending || tracker.kind !== "pdf" || pending.leaf !== tracker.leaf) return false;
    return tracker.file.path === pending.path;
  }
  shouldKeepPendingPdfRestore(leaf) {
    const pending = this.pendingPdfRestore;
    if (!pending || !leaf || pending.leaf !== leaf || !this.isLeafInWorkspace(leaf) || detectDeepLink(this.getOpenContext(leaf))) {
      return false;
    }
    const path = this.getLeafPath(leaf);
    return path === null || path === pending.path;
  }
  isPendingPdfRestoreContextValid(pending) {
    if (Date.now() >= pending.deadlineAt || !this.isLeafInWorkspace(pending.leaf) || this.app.workspace.getMostRecentLeaf() !== pending.leaf || detectDeepLink(this.getOpenContext(pending.leaf))) {
      return false;
    }
    const path = this.getLeafPath(pending.leaf);
    return path === null || path === pending.path;
  }
  refreshPendingPdfIntentTarget(pending, fallback) {
    var _a;
    const view = pending.leaf.view;
    const target = (_a = view.containerEl) != null ? _a : fallback;
    if (target === pending.intentTarget) return;
    if (pending.intentTarget) {
      for (const eventName of PDF_USER_SCROLL_EVENTS) {
        pending.intentTarget.removeEventListener(eventName, this.onPdfUserScrollIntentBound);
      }
    }
    pending.intentTarget = target;
    for (const eventName of PDF_USER_SCROLL_EVENTS) {
      target.addEventListener(eventName, this.onPdfUserScrollIntentBound, { passive: true });
    }
  }
  releasePendingPdfRestore(pending) {
    var _a;
    if (this.pendingPdfRestore !== pending) return;
    if (this.isLeafInWorkspace(pending.leaf) && this.app.workspace.getMostRecentLeaf() === pending.leaf && this.getLeafPath(pending.leaf) === pending.path) {
      const latestTracker = this.createTracker(pending.leaf);
      if (latestTracker && latestTracker.kind === "pdf" && latestTracker.file.path === pending.path && ((_a = this.tracker) == null ? void 0 : _a.scrollEl) !== latestTracker.scrollEl) {
        this.detachTracker();
        this.mountTracker(latestTracker);
      }
    }
    this.cancelPendingPdfRestore();
  }
  cancelPendingPdfRestore() {
    const pending = this.pendingPdfRestore;
    this.pdfRestoreToken += 1;
    this.pendingPdfRestore = null;
    if (!pending) return;
    if (pending.timer !== null) clearPluginTimeout(pending.timer);
    if (pending.deadlineTimer !== null) clearPluginTimeout(pending.deadlineTimer);
    if (pending.intentTarget) {
      for (const eventName of PDF_USER_SCROLL_EVENTS) {
        pending.intentTarget.removeEventListener(eventName, this.onPdfUserScrollIntentBound);
      }
    }
  }
  isSupportedLeaf(leaf) {
    const type = leaf.view.getViewType();
    if (type === "markdown") return true;
    const path = this.getLeafPath(leaf);
    return type === "pdf" && (path == null ? void 0 : path.toLowerCase().endsWith(".pdf")) === true;
  }
  detachTracker() {
    var _a, _b, _c;
    this.cancelScheduledScroll();
    const tracker = this.tracker;
    if (!tracker) return;
    this.debug("tracker.detached", (_a = this.describeTracker(tracker)) != null ? _a : {});
    tracker.scrollEl.removeEventListener("scroll", this.onScrollBound);
    tracker.clearMark();
    this.tracker = null;
    (_c = (_b = this.options).onTrackerChange) == null ? void 0 : _c.call(_b, null);
  }
  mountTracker(tracker) {
    var _a, _b, _c, _d, _e;
    this.tracker = tracker;
    tracker.scrollEl.addEventListener("scroll", this.onScrollBound, { passive: true });
    this.debug("tracker.mounted", (_a = this.describeTracker(tracker)) != null ? _a : {});
    (_c = (_b = this.options).onTrackerChange) == null ? void 0 : _c.call(_b, tracker);
    (_e = (_d = this.options).onTrackerUpdate) == null ? void 0 : _e.call(_d, tracker);
  }
  cancelScheduledScroll() {
    var _a;
    if (this.scrollFrame === null) return;
    (_a = this.cancelAnimationFrame) == null ? void 0 : _a.call(this, this.scrollFrame);
    this.scrollFrame = null;
  }
  debug(event, details = {}) {
    var _a, _b;
    try {
      (_b = (_a = this.options).onDebug) == null ? void 0 : _b.call(_a, event, details);
    } catch (error) {
      console.error("\u9605\u8BFB\u8FDB\u5EA6\u8C03\u8BD5\u4E8B\u4EF6\u8BB0\u5F55\u5931\u8D25", error);
    }
  }
  workspaceSnapshot() {
    const rootLeaves = [];
    this.app.workspace.iterateRootLeaves((leaf) => {
      const description = this.describeLeaf(leaf);
      if (description) rootLeaves.push(description);
    });
    return {
      mostRecentLeaf: this.describeLeaf(this.app.workspace.getMostRecentLeaf()),
      rootLeaves
    };
  }
  describeLeaf(leaf) {
    if (!leaf) return null;
    return {
      type: leaf.view.getViewType(),
      path: this.getLeafPath(leaf),
      supported: this.isSupportedLeaf(leaf),
      inWorkspace: this.isLeafInWorkspace(leaf)
    };
  }
  describeTracker(tracker) {
    if (!tracker) return null;
    return {
      kind: tracker.kind,
      path: tracker.file.path,
      leaf: this.describeLeaf(tracker.leaf)
    };
  }
  cancelRetry() {
    if (this.retryTimer === null) return;
    clearPluginTimeout(this.retryTimer);
    this.retryTimer = null;
  }
  onRename(file, oldPath) {
    var _a;
    this.invalidateDeepLinkReuse();
    if (((_a = this.pendingPdfRestore) == null ? void 0 : _a.path) === oldPath) this.cancelPendingPdfRestore();
    this.store.renamePath(oldPath, file.path);
    this.deletedPaths.add(oldPath);
    this.deletedPaths.delete(file.path);
    this.app.workspace.iterateAllLeaves((leaf) => {
      if (this.openedPathByLeaf.get(leaf) === oldPath || this.getLeafPath(leaf) === file.path) {
        this.openedPathByLeaf.set(leaf, file.path);
      }
    });
    this.flushStore();
  }
  onDelete(file) {
    var _a, _b;
    this.invalidateDeepLinkReuse();
    if (((_a = this.pendingPdfRestore) == null ? void 0 : _a.path) === file.path) this.cancelPendingPdfRestore();
    this.deletedPaths.add(file.path);
    this.store.deletePath(file.path);
    this.app.workspace.iterateAllLeaves((leaf) => {
      if (this.openedPathByLeaf.get(leaf) === file.path || this.getLeafPath(leaf) === file.path) {
        this.openedPathByLeaf.delete(leaf);
      }
    });
    this.attachGeneration += 1;
    this.cancelRetry();
    const trackerPath = this.tracker ? (_b = this.getLeafPath(this.tracker.leaf)) != null ? _b : this.tracker.file.path : null;
    if (trackerPath === file.path) this.detachTracker();
    this.flushStore();
  }
  isLeafInWorkspace(target) {
    let found = false;
    this.app.workspace.iterateAllLeaves((leaf) => {
      if (leaf === target) found = true;
    });
    return found;
  }
  registerWorkspaceEvent(ref) {
    this.eventCleanups.push(() => this.app.workspace.offref(ref));
  }
  registerVaultEvent(ref) {
    this.eventCleanups.push(() => this.app.vault.offref(ref));
  }
  flushStore() {
    void this.store.flush().catch((error) => {
      console.error("\u9605\u8BFB\u8FDB\u5EA6\u4FDD\u5B58\u5931\u8D25", error);
    });
  }
};
function isPdfNativePageJump(current, target) {
  if (current.kind !== "pdf" || target.kind !== "pdf") return false;
  if (current.page === void 0 || target.page === void 0) return false;
  return current.page > 1 && current.page !== target.page;
}
function isPdfRestoreTarget(current, target) {
  if (current.kind !== "pdf" || target.kind !== "pdf") return false;
  if (target.page !== void 0) {
    if (current.page !== target.page) return false;
    if (target.pageOffset === void 0 || current.pageOffset === void 0) return true;
    return Math.abs(current.pageOffset - target.pageOffset) <= PDF_PAGE_OFFSET_TOLERANCE;
  }
  if (Math.abs(current.progress - target.progress) <= 0.02) return true;
  const scrollTolerance = Math.max(24, target.scrollTop * 0.02);
  return Math.abs(current.scrollTop - target.scrollTop) <= scrollTolerance;
}

// src/main.ts
var STORE_DEBOUNCE_MS = 1500;
var ReadingProgressPlugin = class extends import_obsidian4.Plugin {
  constructor() {
    super(...arguments);
    this.store = null;
    this.coordinator = null;
    this.statusBar = null;
    this.debugLogger = null;
  }
  async onload() {
    const store = await ReadingStateStore.load(this, STORE_DEBOUNCE_MS);
    const messages = getMessages(import_obsidian4.moment.locale());
    this.store = store;
    const debugLogger = new LocalDebugLogger(
      this.app.vault.adapter,
      (0, import_obsidian4.normalizePath)(`${this.app.vault.configDir}/plugins/${this.manifest.id}/debug.log`),
      store.getData().settings.debugLogging
    );
    this.debugLogger = debugLogger;
    debugLogger.log("plugin.load", {
      pluginVersion: this.manifest.version,
      settings: { ...store.getData().settings },
      readOnlyStore: store.isReadOnly()
    });
    const coordinator = new WorkspaceCoordinator(this.app, store, createTrackedView, {
      readFile: (file) => this.app.vault.cachedRead(file),
      onTrackerChange: () => {
        var _a;
        return (_a = this.statusBar) == null ? void 0 : _a.update();
      },
      onTrackerUpdate: (_tracker, position) => {
        var _a;
        return (_a = this.statusBar) == null ? void 0 : _a.update(position);
      },
      onDebug: (event, details) => debugLogger.log(event, details)
    });
    this.coordinator = coordinator;
    this.statusBar = new StatusBarController(
      this,
      store,
      coordinator,
      messages,
      (event, details) => debugLogger.log(event, details)
    );
    this.addCommand({
      id: "set-reading-bookmark",
      name: messages.commandSetBookmark,
      checkCallback: (checking) => this.runAction(checking, "bookmark", () => {
        var _a;
        return (_a = this.statusBar) == null ? void 0 : _a.setBookmark();
      })
    });
    this.addCommand({
      id: "go-to-reading-bookmark",
      name: messages.commandGoToBookmark,
      checkCallback: (checking) => this.runAction(checking, "goToBookmark", () => {
        var _a;
        return (_a = this.statusBar) == null ? void 0 : _a.goToBookmark();
      })
    });
    this.addCommand({
      id: "remove-reading-bookmark",
      name: messages.commandRemoveBookmark,
      checkCallback: (checking) => this.runAction(checking, "removeBookmark", () => {
        var _a;
        return (_a = this.statusBar) == null ? void 0 : _a.removeBookmark();
      })
    });
    this.addCommand({
      id: "reset-reading-progress",
      name: messages.commandResetProgress,
      checkCallback: (checking) => this.runAction(checking, "resetProgress", () => {
        var _a;
        return (_a = this.statusBar) == null ? void 0 : _a.resetProgress();
      })
    });
    this.addSettingTab(new ReadingProgressSettingTab(
      this.app,
      this,
      store,
      debugLogger,
      messages
    ));
    coordinator.start();
    this.app.workspace.onLayoutReady(() => {
      debugLogger.log("workspace.layout-ready");
      coordinator.scheduleAttach();
    });
  }
  onunload() {
    void this.performUnload();
  }
  async performUnload() {
    const coordinator = this.coordinator;
    const statusBar = this.statusBar;
    const store = this.store;
    const debugLogger = this.debugLogger;
    this.coordinator = null;
    this.statusBar = null;
    this.store = null;
    this.debugLogger = null;
    debugLogger == null ? void 0 : debugLogger.log("plugin.unload");
    const failures = await cleanupReadingProgressPlugin({
      stopCoordinator: async () => {
        await (coordinator == null ? void 0 : coordinator.stop());
      },
      destroyStatusBar: () => statusBar == null ? void 0 : statusBar.destroy(),
      destroyStore: async () => {
        await (store == null ? void 0 : store.destroy());
      }
    });
    if (failures.length > 0) console.error("\u9605\u8BFB\u8FDB\u5EA6\u63D2\u4EF6\u5378\u8F7D\u6E05\u7406\u5931\u8D25", failures);
    debugLogger == null ? void 0 : debugLogger.log("plugin.unload-complete", { failures: failures.length });
    await (debugLogger == null ? void 0 : debugLogger.flush());
  }
  runAction(checking, action, callback) {
    var _a;
    if (!((_a = this.statusBar) == null ? void 0 : _a.canRun(action))) return false;
    if (!checking) callback();
    return true;
  }
};

/* nosourcemap */