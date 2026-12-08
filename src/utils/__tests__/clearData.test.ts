import AsyncStorage from "@react-native-async-storage/async-storage";
import { STORAGE_KEYS } from "../../constants/storage";
import { addHistoryEntry } from "../../hooks/useHistory";
import { clearAllAppStorage, collectAppStorage } from "../backup";

describe("backup and clear all", () => {
  it("includes reading plans in the backup and erases them", async () => {
    await AsyncStorage.setItem("bible_reading_plan_bible_plans", "[1]");
    expect((await collectAppStorage())[STORAGE_KEYS.BIBLE_PLANS]).toBe("[1]");
    await clearAllAppStorage();
    expect(
      await AsyncStorage.getItem("bible_reading_plan_bible_plans"),
    ).toBeNull();
  });

  it("keeps one history entry per verse, newest first", async () => {
    const entry = {
      version: "NAA",
      bookAbbrev: "gn",
      bookName: "Gênesis",
      chapter: 1,
      verse: 1,
    };
    await addHistoryEntry(entry);
    await addHistoryEntry({ ...entry, chapter: 2 });
    await addHistoryEntry(entry);
    const saved = JSON.parse(
      (await AsyncStorage.getItem(STORAGE_KEYS.BIBLE_HISTORY))!,
    );
    expect(saved.map((item: { chapter: number }) => item.chapter)).toEqual([
      1, 2,
    ]);
  });
});
