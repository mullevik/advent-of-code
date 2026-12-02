import { Completion, loadSecretsFromLocal } from "./base";
import { buildTable, getSheet, writeDataToSheet } from "./sheets";

test("should be able to read/write to google sheets", async () => {
  const secrets = loadSecretsFromLocal();
  const sheet = await getSheet(
    secrets.googleSheetId,
    "test",
    secrets.googleServiceAccountClientEmail,
    secrets.googleServiceAccountPrivateKey,
  );

  await writeDataToSheet(sheet, [["foo", "bar"]]);
  await sheet.loadCells();
  expect(await sheet.getCell(0, 0).value).toBe("foo");
  expect(await sheet.getCell(0, 1).value).toBe("bar");
});

test("should build table from members", () => {
  let barCompletions: Completion[] = [...Array(12).keys()].map(() => {
    return { firstPart: null, secondPart: null };
  });
  barCompletions[0].firstPart = new Date(2026, 11, 1, 10, 0);
  barCompletions[0].secondPart = new Date(2026, 11, 1, 10, 30);
  barCompletions[1].firstPart = new Date(2026, 11, 2, 10, 0);

  let fooCompletions: Completion[] = [...Array(12).keys()].map(() => {
    return { firstPart: null, secondPart: null };
  });
  fooCompletions[0].firstPart = new Date(2026, 11, 1, 9, 0);
  fooCompletions[0].secondPart = new Date(2026, 11, 1, 11, 30);

  const table = buildTable([
    {
      name: "foo",
      n_stars: 0,
      completions: fooCompletions,
    },
    {
      name: "bar",
      n_stars: 2,
      completions: barCompletions,
    },
  ]);
  expect(table).toEqual([
    [
      "day",
      "name",
      "part 1 completion",
      "part 2 completion",
      "turnaround time",
    ],
    ["02", "bar", "2026-12-02 10:00:00", "", ""],
    [
      "01",
      "bar",
      "2026-12-01 10:00:00",
      "2026-12-01 10:30:00",
      "4 hours 30 minutes",
    ],
    [
      "01",
      "foo",
      "2026-12-01 09:00:00",
      "2026-12-01 11:30:00",
      "5 hours 30 minutes",
    ],
  ]);
});
