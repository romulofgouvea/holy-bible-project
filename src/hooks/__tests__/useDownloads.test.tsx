import React from "react";
import { act, renderHook, waitFor } from "@testing-library/react-native";
import { AudioService } from "../../services/AudioService";
import { clearAllAppStorage } from "../../utils/backup";
import { DownloadsProvider, useDownloads } from "../useDownloads";

jest.mock("../useAudioSettings", () => ({
  useAudioSettings: () => ({ selectedVoice: "voz" }),
}));

it("cancels the download queue when all data is cleared", async () => {
  jest.spyOn(AudioService, "listDownloadedChapters").mockResolvedValue([]);
  jest.spyOn(AudioService, "getVersionDownloadedSize").mockResolvedValue(0);
  jest
    .spyOn(AudioService, "downloadChapterAudio")
    .mockReturnValue(new Promise(() => {}));
  const { result } = renderHook(() => useDownloads("ARA"), {
    wrapper: ({ children }: { children: React.ReactNode }) => (
      <DownloadsProvider>{children}</DownloadsProvider>
    ),
  });
  await waitFor(() => expect(result.current.isLoaded).toBe(true));
  act(() => result.current.enqueueBook("gn"));
  act(() => result.current.enqueueBook("ex"));
  expect(result.current.queueCount).toBe(1);

  await act(async () => {
    await clearAllAppStorage();
  });
  await waitFor(() => expect(result.current.queueCount).toBe(0));
});
