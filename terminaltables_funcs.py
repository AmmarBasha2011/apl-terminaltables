"""مولّد تلقائياً — مكتبة terminaltables لـ APL.

جداول الطرفية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية terminaltables، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TERMINALTABLES_FUNCS = {
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل": "terminaltables.base_table.BaseTable",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_جين_تابل": "terminaltables.base_table.BaseTable.gen_table",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_جين_رو_أسطر": "terminaltables.base_table.BaseTable.gen_row_lines",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_هوريزونتال_بوردير": "terminaltables.base_table.BaseTable.horizontal_border",
    "تيرمنال_تيبلز_اسي_تابل_اسي_تابل": "terminaltables.ascii_table.AsciiTable",
    "تيرمنال_تيبلز_اسي_تابل_اسي_تابل_كولومن_أقصى_ويدث": "terminaltables.ascii_table.AsciiTable.column_max_width",
    "تيرمنال_تيبلز_بويلد_بويلد_بوردير": "terminaltables.build.build_border",
    "تيرمنال_تيبلز_بويلد_بويلد_رو": "terminaltables.build.build_row",
    "تيرمنال_تيبلز_بويلد_سطّح": "terminaltables.build.flatten",
    "تيرمنال_تيبلز_بويلد_كومبين": "terminaltables.build.combine",
    "تيرمنال_تيبلز_تيرمينال_يو_تيرمينال_حجم": "terminaltables.terminal_io.terminal_size",
    "تيرمنال_تيبلز_تيرمينال_يو_جلب_كونسول_معلومات": "terminaltables.terminal_io.get_console_info",
    "تيرمنال_تيبلز_تيرمينال_يو_ضبط_تيرمينال_تيتل": "terminaltables.terminal_io.set_terminal_title",
    "تيرمنال_تيبلز_جيثوب_تابل_جيثوب_فلافوريد_ماركدون_تابل": "terminaltables.github_table.GithubFlavoredMarkdownTable",
    "تيرمنال_تيبلز_جيثوب_تابل_جيثوب_فلافوريد_ماركدون_تابل_جين_تابل": "terminaltables.github_table.GithubFlavoredMarkdownTable.gen_table",
    "تيرمنال_تيبلز_جيثوب_تابل_جيثوب_فلافوريد_ماركدون_تابل_هوريزونتال_بوردير": "terminaltables.github_table.GithubFlavoredMarkdownTable.horizontal_border",
    "تيرمنال_تيبلز_وثير_تابليس_بورسيلين_تابل": "terminaltables.other_tables.PorcelainTable",
    "تيرمنال_تيبلز_وثير_تابليس_داوبل_تابل": "terminaltables.other_tables.DoubleTable",
    "تيرمنال_تيبلز_وثير_تابليس_سينجل_تابل": "terminaltables.other_tables.SingleTable",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل": "terminaltables.other_tables.WindowsTable",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل": "terminaltables.other_tables.WindowsTableDouble",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل": "terminaltables.other_tables.UnixTable",
    "تيرمنال_تيبلز_ويدث_اند_اليجنمينت_أقصى_ديمينسيونس": "terminaltables.width_and_alignment.max_dimensions",
    "تيرمنال_تيبلز_ويدث_اند_اليجنمينت_اليجن_اند_حشو_سيل": "terminaltables.width_and_alignment.align_and_pad_cell",
    "تيرمنال_تيبلز_ويدث_اند_اليجنمينت_تابل_ويدث": "terminaltables.width_and_alignment.table_width",
    "تيرمنال_تيبلز_ويدث_اند_اليجنمينت_فيسيبل_ويدث": "terminaltables.width_and_alignment.visible_width",
    "تيرمنال_تيبلز_ويدث_اند_اليجنمينت_كولومن_أقصى_ويدث": "terminaltables.width_and_alignment.column_max_width",
}

TERMINALTABLES_CONSTS = {
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_F_INNER_فيرتيكال": "terminaltables.base_table.BaseTable.CHAR_F_INNER_VERTICAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_F_INNER_هوريزونتال": "terminaltables.base_table.BaseTable.CHAR_F_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_F_INNER_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_F_INNER_INTERSECT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_F_OUTER_LEFT_فيرتيكال": "terminaltables.base_table.BaseTable.CHAR_F_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_F_OUTER_LEFT_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_F_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_F_OUTER_RIGHT_فيرتيكال": "terminaltables.base_table.BaseTable.CHAR_F_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_F_OUTER_RIGHT_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_F_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_H_INNER_فيرتيكال": "terminaltables.base_table.BaseTable.CHAR_H_INNER_VERTICAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_H_INNER_هوريزونتال": "terminaltables.base_table.BaseTable.CHAR_H_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_H_INNER_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_H_INNER_INTERSECT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_H_OUTER_LEFT_فيرتيكال": "terminaltables.base_table.BaseTable.CHAR_H_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_H_OUTER_LEFT_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_H_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_H_OUTER_RIGHT_فيرتيكال": "terminaltables.base_table.BaseTable.CHAR_H_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_H_OUTER_RIGHT_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_H_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_INNER_فيرتيكال": "terminaltables.base_table.BaseTable.CHAR_INNER_VERTICAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_INNER_هوريزونتال": "terminaltables.base_table.BaseTable.CHAR_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_INNER_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_INNER_INTERSECT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_LEFT_فيرتيكال": "terminaltables.base_table.BaseTable.CHAR_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_LEFT_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_RIGHT_فيرتيكال": "terminaltables.base_table.BaseTable.CHAR_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_RIGHT_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_TOP_LEFT": "terminaltables.base_table.BaseTable.CHAR_OUTER_TOP_LEFT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_TOP_RIGHT": "terminaltables.base_table.BaseTable.CHAR_OUTER_TOP_RIGHT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_TOP_هوريزونتال": "terminaltables.base_table.BaseTable.CHAR_OUTER_TOP_HORIZONTAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_TOP_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_OUTER_TOP_INTERSECT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_بوتوم_LEFT": "terminaltables.base_table.BaseTable.CHAR_OUTER_BOTTOM_LEFT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_بوتوم_RIGHT": "terminaltables.base_table.BaseTable.CHAR_OUTER_BOTTOM_RIGHT",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_بوتوم_هوريزونتال": "terminaltables.base_table.BaseTable.CHAR_OUTER_BOTTOM_HORIZONTAL",
    "تيرمنال_تيبلز_أساس_تابل_أساس_تابل_CHAR_OUTER_بوتوم_ينتيرسيكت": "terminaltables.base_table.BaseTable.CHAR_OUTER_BOTTOM_INTERSECT",
    "تيرمنال_تيبلز_تيرمينال_يو_IS_نوافذ": "terminaltables.terminal_io.IS_WINDOWS",
    "تيرمنال_تيبلز_تيرمينال_يو_STD_ERROR_هاندل": "terminaltables.terminal_io.STD_ERROR_HANDLE",
    "تيرمنال_تيبلز_تيرمينال_يو_STD_اوتبوت_هاندل": "terminaltables.terminal_io.STD_OUTPUT_HANDLE",
    "تيرمنال_تيبلز_تيرمينال_يو_افتراضي_WIDTH": "terminaltables.terminal_io.DEFAULT_WIDTH",
    "تيرمنال_تيبلز_تيرمينال_يو_افتراضي_هيغت": "terminaltables.terminal_io.DEFAULT_HEIGHT",
    "تيرمنال_تيبلز_تيرمينال_يو_ينفاليد_هاندل_VALUE": "terminaltables.terminal_io.INVALID_HANDLE_VALUE",
    "تيرمنال_تيبلز_وثير_تابليس_IS_نوافذ": "terminaltables.other_tables.IS_WINDOWS",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_F_INNER_فيرتيكال": "terminaltables.other_tables.WindowsTable.CHAR_F_INNER_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_F_INNER_هوريزونتال": "terminaltables.other_tables.WindowsTable.CHAR_F_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_F_INNER_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_F_INNER_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_F_OUTER_LEFT_فيرتيكال": "terminaltables.other_tables.WindowsTable.CHAR_F_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_F_OUTER_LEFT_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_F_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_F_OUTER_RIGHT_فيرتيكال": "terminaltables.other_tables.WindowsTable.CHAR_F_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_F_OUTER_RIGHT_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_F_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_H_INNER_فيرتيكال": "terminaltables.other_tables.WindowsTable.CHAR_H_INNER_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_H_INNER_هوريزونتال": "terminaltables.other_tables.WindowsTable.CHAR_H_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_H_INNER_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_H_INNER_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_H_OUTER_LEFT_فيرتيكال": "terminaltables.other_tables.WindowsTable.CHAR_H_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_H_OUTER_LEFT_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_H_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_H_OUTER_RIGHT_فيرتيكال": "terminaltables.other_tables.WindowsTable.CHAR_H_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_H_OUTER_RIGHT_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_H_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_INNER_فيرتيكال": "terminaltables.other_tables.WindowsTable.CHAR_INNER_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_INNER_هوريزونتال": "terminaltables.other_tables.WindowsTable.CHAR_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_INNER_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_INNER_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_LEFT_فيرتيكال": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_LEFT_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_RIGHT_فيرتيكال": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_RIGHT_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_TOP_LEFT": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_TOP_LEFT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_TOP_RIGHT": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_TOP_RIGHT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_TOP_هوريزونتال": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_TOP_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_TOP_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_TOP_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_بوتوم_LEFT": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_BOTTOM_LEFT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_بوتوم_RIGHT": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_BOTTOM_RIGHT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_بوتوم_هوريزونتال": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_BOTTOM_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_CHAR_OUTER_بوتوم_ينتيرسيكت": "terminaltables.other_tables.WindowsTable.CHAR_OUTER_BOTTOM_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_F_INNER_فيرتيكال": "terminaltables.other_tables.WindowsTableDouble.CHAR_F_INNER_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_F_INNER_هوريزونتال": "terminaltables.other_tables.WindowsTableDouble.CHAR_F_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_F_INNER_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_F_INNER_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_F_OUTER_LEFT_فيرتيكال": "terminaltables.other_tables.WindowsTableDouble.CHAR_F_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_F_OUTER_LEFT_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_F_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_F_OUTER_RIGHT_فيرتيكال": "terminaltables.other_tables.WindowsTableDouble.CHAR_F_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_F_OUTER_RIGHT_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_F_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_H_INNER_فيرتيكال": "terminaltables.other_tables.WindowsTableDouble.CHAR_H_INNER_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_H_INNER_هوريزونتال": "terminaltables.other_tables.WindowsTableDouble.CHAR_H_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_H_INNER_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_H_INNER_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_H_OUTER_LEFT_فيرتيكال": "terminaltables.other_tables.WindowsTableDouble.CHAR_H_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_H_OUTER_LEFT_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_H_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_H_OUTER_RIGHT_فيرتيكال": "terminaltables.other_tables.WindowsTableDouble.CHAR_H_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_H_OUTER_RIGHT_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_H_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_INNER_فيرتيكال": "terminaltables.other_tables.WindowsTableDouble.CHAR_INNER_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_INNER_هوريزونتال": "terminaltables.other_tables.WindowsTableDouble.CHAR_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_INNER_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_INNER_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_LEFT_فيرتيكال": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_LEFT_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_RIGHT_فيرتيكال": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_RIGHT_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_TOP_LEFT": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_TOP_LEFT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_TOP_RIGHT": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_TOP_RIGHT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_TOP_هوريزونتال": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_TOP_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_TOP_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_TOP_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_بوتوم_LEFT": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_BOTTOM_LEFT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_بوتوم_RIGHT": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_BOTTOM_RIGHT",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_بوتوم_هوريزونتال": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_BOTTOM_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_نوافذ_تابل_داوبل_CHAR_OUTER_بوتوم_ينتيرسيكت": "terminaltables.other_tables.WindowsTableDouble.CHAR_OUTER_BOTTOM_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_F_INNER_فيرتيكال": "terminaltables.other_tables.UnixTable.CHAR_F_INNER_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_F_INNER_هوريزونتال": "terminaltables.other_tables.UnixTable.CHAR_F_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_F_INNER_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_F_INNER_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_F_OUTER_LEFT_فيرتيكال": "terminaltables.other_tables.UnixTable.CHAR_F_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_F_OUTER_LEFT_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_F_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_F_OUTER_RIGHT_فيرتيكال": "terminaltables.other_tables.UnixTable.CHAR_F_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_F_OUTER_RIGHT_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_F_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_H_INNER_فيرتيكال": "terminaltables.other_tables.UnixTable.CHAR_H_INNER_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_H_INNER_هوريزونتال": "terminaltables.other_tables.UnixTable.CHAR_H_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_H_INNER_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_H_INNER_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_H_OUTER_LEFT_فيرتيكال": "terminaltables.other_tables.UnixTable.CHAR_H_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_H_OUTER_LEFT_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_H_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_H_OUTER_RIGHT_فيرتيكال": "terminaltables.other_tables.UnixTable.CHAR_H_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_H_OUTER_RIGHT_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_H_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_INNER_فيرتيكال": "terminaltables.other_tables.UnixTable.CHAR_INNER_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_INNER_هوريزونتال": "terminaltables.other_tables.UnixTable.CHAR_INNER_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_INNER_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_INNER_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_LEFT_فيرتيكال": "terminaltables.other_tables.UnixTable.CHAR_OUTER_LEFT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_LEFT_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_OUTER_LEFT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_RIGHT_فيرتيكال": "terminaltables.other_tables.UnixTable.CHAR_OUTER_RIGHT_VERTICAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_RIGHT_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_OUTER_RIGHT_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_TOP_LEFT": "terminaltables.other_tables.UnixTable.CHAR_OUTER_TOP_LEFT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_TOP_RIGHT": "terminaltables.other_tables.UnixTable.CHAR_OUTER_TOP_RIGHT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_TOP_هوريزونتال": "terminaltables.other_tables.UnixTable.CHAR_OUTER_TOP_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_TOP_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_OUTER_TOP_INTERSECT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_بوتوم_LEFT": "terminaltables.other_tables.UnixTable.CHAR_OUTER_BOTTOM_LEFT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_بوتوم_RIGHT": "terminaltables.other_tables.UnixTable.CHAR_OUTER_BOTTOM_RIGHT",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_بوتوم_هوريزونتال": "terminaltables.other_tables.UnixTable.CHAR_OUTER_BOTTOM_HORIZONTAL",
    "تيرمنال_تيبلز_وثير_تابليس_ونيكس_تابل_CHAR_OUTER_بوتوم_ينتيرسيكت": "terminaltables.other_tables.UnixTable.CHAR_OUTER_BOTTOM_INTERSECT",
}

IMPORT_MODULES = ['terminaltables', 'terminaltables.ascii_table', 'terminaltables.base_table', 'terminaltables.build', 'terminaltables.github_table', 'terminaltables.other_tables', 'terminaltables.terminal_io', 'terminaltables.width_and_alignment']
IMPORT_CHECK = r"(?<![\w.])(?:terminaltables)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TERMINALTABLES_HELP = [
    "# terminaltables - جداول الطرفية",
]

_TERMINALTABLES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _terminaltables_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TERMINALTABLES_CONSTS:
        return TERMINALTABLES_CONSTS[word]
    if word in TERMINALTABLES_FUNCS:
        return TERMINALTABLES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TERMINALTABLES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TERMINALTABLES_TOKEN.sub(_terminaltables_replace, text)
