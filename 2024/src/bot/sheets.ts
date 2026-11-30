import {
  GoogleSpreadsheet,
  GoogleSpreadsheetWorksheet,
} from "google-spreadsheet";
import { Member } from "./base";
import { JWT } from "google-auth-library";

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
    timeStyle: "short",
    timeZone: "Europe/Prague",
  }).format(d);
  const [firstPart, secondPart] = csDateString.split(" ");
  const [day, month, year] = firstPart.split(".");
  const [hours, minutes] = secondPart.split(":");

  return `${year}-${month}-${day} ${hours.padStart(2, "0")}:${minutes.padStart(2, "0")}`;
}

const N_DAYS = 12;

export function buildTable(members: Member[]): string[][] {
  let header = ["day", "name", "part 1 completion", "part 2 completion"];

  let rows = [header];

  for (const member of members) {
    for (const i of Array(N_DAYS).keys()) {
      const has_completion =
        member.completions[i].firstPart !== null ||
        member.completions[i].secondPart !== null;

      if (has_completion) {
        const first = member.completions[i].firstPart;
        const second = member.completions[i].secondPart;
        const row = [
          (i + 1).toString().padStart(2, "0"),
          member.name,
          first === null ? "" : formatDate(first),
          second === null ? "" : formatDate(second),
        ];
        rows.push(row);
      }
    }
  }

  return rows;
}
