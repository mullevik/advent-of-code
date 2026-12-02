import {
  GoogleSpreadsheet,
  GoogleSpreadsheetWorksheet,
} from "google-spreadsheet";
import { Member } from "./base";
import { JWT } from "google-auth-library";
import { prettyTime } from "./slack";
import { AOC_STARTS } from "./aoc";

export function createGoogleSheetsJWT(email: string, key: string): JWT {
  return new JWT({
    email: email,
    key: key,
    scopes: ["https://www.googleapis.com/auth/spreadsheets"],
  });
}

export async function getSheet(
  sheetId: string,
  sheetTitle: string,
  clientEmail: string,
  privateKey: string,
): Promise<GoogleSpreadsheetWorksheet> {
  const jwt = createGoogleSheetsJWT(clientEmail, privateKey);
  const doc = new GoogleSpreadsheet(sheetId, jwt);
  await doc.loadInfo();
  const sheet = await doc.sheetsByTitle[sheetTitle];
  return sheet;
}

export async function writeDataToSheet(
  sheet: GoogleSpreadsheetWorksheet,
  data: string[][],
) {
  await sheet.clear();
  await sheet.setHeaderRow(data[0]);
  await sheet.addRows(data.slice(1));
}

function formatDate(d: Date): string {
  const csDateString = new Intl.DateTimeFormat("cs-CZ", {
    dateStyle: "short",
    timeStyle: "long",
    timeZone: "Europe/Prague",
  }).format(d);
  const [firstPart, secondPart] = csDateString.split(" ");
  const [day, month, year] = firstPart.split(".");
  const [hours, minutes, seconds] = secondPart.split(":");

  return `${d.getFullYear()}-${month}-${day} ${hours.padStart(2, "0")}:${minutes.padStart(2, "0")}:${seconds.padStart(2, "0")}`;
}

const N_DAYS = 12;

export function buildTable(members: Member[]): string[][] {
  let header = ["day", "name", "part 1 completion", "part 2 completion", "turnaround time"];

  let rows = [header];
  for (const i of [...Array(N_DAYS).keys()].reverse()) {
    const sortedMembers = [...members].sort((a, b) => {
      const aSecondPart =
        a.completions[i].secondPart === null
          ? new Date(3000, 1, 1)
          : a.completions[i].secondPart;
      const bSecondPart =
        b.completions[i].secondPart === null
          ? new Date(3000, 1, 1)
          : b.completions[i].secondPart;

      if (aSecondPart.getTime() < bSecondPart.getTime()) {
        return -1;
      } else if (aSecondPart.getTime() > bSecondPart.getTime()) {
        return 1;
      }

      const aFirstPart =
        a.completions[i].firstPart === null
          ? new Date(3000, 1, 1)
          : a.completions[i].firstPart;
      const bFirstPart =
        b.completions[i].firstPart === null
          ? new Date(3000, 1, 1)
          : b.completions[i].firstPart;

      if (aFirstPart.getTime() < bFirstPart.getTime()) {
        return -1;
      } else if (aSecondPart.getTime() > bSecondPart.getTime()) {
        return 1;
      }
      return 0;
    });
    for (const member of sortedMembers) {
      const has_completion =
        member.completions[i].firstPart !== null ||
        member.completions[i].secondPart !== null;

      if (has_completion) {
        const first = member.completions[i].firstPart;
        const second = member.completions[i].secondPart;

        const duration =
          member.completions[i].secondPart === null
            ? ""
            : prettyTime(
                member.completions[i].secondPart.getTime() -
                  AOC_STARTS[i].getTime(),
              );

        const row = [
          (i + 1).toString().padStart(2, "0"),
          member.name,
          first === null ? "" : formatDate(first),
          second === null ? "" : formatDate(second),
          duration,
        ];
        rows.push(row);
      }
    }
  }

  return rows;
}
