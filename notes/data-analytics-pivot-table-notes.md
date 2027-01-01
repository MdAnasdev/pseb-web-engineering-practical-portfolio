# Data Analytics: PivotTable Revision Notes

Revision notes from DigiSkills Data Analytics practice (31 Dec 2026).

## What a PivotTable does
- It summarises a large table by grouping rows and adding up a value field.
- Example: group sales rows by Region and show total Sales per region.

## Steps in Excel
1. Select the whole data range, including the header row.
2. Insert > PivotTable, and place it on a new worksheet.
3. Drag the grouping field (for example Region) into Rows.
4. Drag the value field (for example Sales) into Values.
5. Check that Values is set to Sum, not Count. Count appears when the
   field contains blanks or text instead of numbers.
6. Format the value field as currency or number with two decimals.

## Checks before trusting the result
- Grand total in the PivotTable must match SUM of the source column.
- Refresh the PivotTable after changing source data (right-click > Refresh).
- Watch for hidden filters: a filtered field silently drops rows.
- Blank cells in the grouping field create a "(blank)" row; decide
  whether those rows belong in the total.

## Useful extras
- Sort regions by total Sales, largest first, to spot the top region.
- Add a Slicer for Region when presenting, so viewers can filter safely
  without editing the PivotTable itself.
- Show values as "% of Grand Total" to compare each region's share.
