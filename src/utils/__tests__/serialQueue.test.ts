import { createSerialQueue } from "../serialQueue";

it("runs read-modify-write tasks in order and survives a failure", async () => {
  const enqueue = createSerialQueue();
  let stored = "";
  const append = (text: string) =>
    enqueue(async () => {
      const current = stored;
      await Promise.resolve();
      stored = current + text;
    });
  const failing = enqueue(async () => {
    throw new Error("x");
  });
  await Promise.all([
    append("a"),
    expect(failing).rejects.toThrow("x"),
    append("b"),
  ]);
  expect(stored).toBe("ab");
});
