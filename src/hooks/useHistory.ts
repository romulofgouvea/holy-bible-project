import AsyncStorage from "@react-native-async-storage/async-storage";
import { useCallback, useEffect, useState } from "react";
import { DeviceEventEmitter } from "react-native";
import { STORAGE_KEYS } from "../constants/storage";
import { createSerialQueue } from "../utils/serialQueue";
import { BACKUP_RESTORED_EVENT } from "../utils/backup";
import { HistoryItem } from "../models";
export type { HistoryItem };

const enqueueWrite = createSerialQueue();

export function addHistoryEntry(entry: Omit<HistoryItem, "timestamp">) {
  return enqueueWrite(() => writeHistoryEntry(entry));
}

async function writeHistoryEntry(entry: Omit<HistoryItem, "timestamp">) {
  try {
    const stored = await AsyncStorage.getItem(STORAGE_KEYS.BIBLE_HISTORY);
    const currentHistory: HistoryItem[] = stored ? JSON.parse(stored) : [];
    const others = currentHistory.filter(
      (item) =>
        !(
          item.version === entry.version &&
          item.bookAbbrev === entry.bookAbbrev &&
          item.chapter === entry.chapter &&
          item.verse === entry.verse
        ),
    );
    const newEntry: HistoryItem = { ...entry, timestamp: Date.now() };
    await AsyncStorage.setItem(
      STORAGE_KEYS.BIBLE_HISTORY,
      JSON.stringify([newEntry, ...others].slice(0, 50)),
    );
  } catch {}
}

export function useHistory() {
  const [history, setHistory] = useState<HistoryItem[]>([]);

  const loadHistory = useCallback(async () => {
    try {
      const stored = await AsyncStorage.getItem(STORAGE_KEYS.BIBLE_HISTORY);
      setHistory(stored ? JSON.parse(stored) : []);
    } catch {}
  }, []);

  const clearHistory = useCallback(async () => {
    await AsyncStorage.removeItem(STORAGE_KEYS.BIBLE_HISTORY);
    setHistory([]);
  }, []);

  useEffect(() => {
    loadHistory();
    const sub = DeviceEventEmitter.addListener(
      BACKUP_RESTORED_EVENT,
      loadHistory,
    );
    return () => sub.remove();
  }, [loadHistory]);

  return { history, clearHistory, loadHistory };
}
