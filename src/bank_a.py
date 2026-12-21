# Practice bank, part A (Weeks 1-4). Written new for practice; not taken from the exam banks.
# Format: (question, [correct, wrong, wrong, wrong], explanation)
# True/False: (statement, True or False, explanation)
# The site shuffles answer choices, so the correct one is always listed first here.

M1 = ("Windows 11 File Management", 1, "Windows", [
("Maya wants to rename a file in File Explorer without using the mouse. Which key does that after she selects the file?", ["F2", "F5", "F12", "Esc"], "F2 puts the selected file's name into edit mode. F5 refreshes the window."),
("You select a file and press Shift + Delete. What happens?", ["The file is deleted permanently, skipping the Recycle Bin", "The file moves to the Recycle Bin", "The file is copied to the Clipboard", "Windows creates a backup copy first"], "Shift + Delete skips the Recycle Bin, so you can't restore the file from there. Windows asks you to confirm first."),
("Which file name would Windows refuse to save?", ["Q3 Budget: Final.xlsx", "Q3 Budget - Final.xlsx", "Q3_Budget_Final.xlsx", "Q3 Budget (Final).xlsx"], "Windows does not allow these characters in a file name: \\ / : * ? \" < > |. The colon is the problem here."),
("In the file name Resume_2027.docx, what is .docx?", ["The file extension, which tells Windows which app opens the file", "The folder the file is stored in", "The file's size", "The date the file was created"], "A file name has two parts: the name and the extension. The extension (usually 3 or 4 letters) links the file to an app."),
("Jordan clicks the first photo in a folder, then holds a key and clicks the tenth photo to select all ten in a row. Which key?", ["Shift", "Ctrl", "Alt", "Tab"], "Shift selects a continuous run of files. Ctrl adds or removes one file at a time."),
("You need to pick three files scattered around a folder, not next to each other. What do you hold while clicking each one?", ["Ctrl", "Shift", "Alt", "Windows key"], "Ctrl + click selects files that aren't next to each other."),
("Which action leaves the original file where it was and puts a duplicate in the new folder?", ["Copy and paste", "Cut and paste", "Drag to the Recycle Bin", "Rename"], "Copying duplicates the file. Cutting moves it, so the original location no longer has it."),
("You want to email 12 photos as one smaller attachment. Which File Explorer feature helps most?", ["Compress them into a zip file", "Change them to read-only", "Pin the folder to Home", "Sort them by date"], "Zipping combines files into one compressed file that's easier to attach and send."),
("Someone sends you a zipped folder. Which button unpacks it into a normal folder?", ["Extract All", "Open With", "Properties", "Share"], "Extract All appears on the toolbar when a zipped folder is selected and copies the files out into a regular folder."),
("Where would you look to see a file's size, location and the date it was last changed?", ["The file's Properties dialog", "The Recycle Bin", "The Start menu", "The taskbar"], "Right-click the file and choose Properties to see its details, including size, location and dates."),
("A web browser saves a file you download. Unless you change the setting, which folder does it go to?", ["Downloads", "Documents", "Desktop", "Pictures"], "Downloads is the default. Move files you want to keep into a better-organized folder."),
("You're in your CIS 146 folder and want a new subfolder called Week 2, keyboard only. Which shortcut makes the folder?", ["Ctrl + Shift + N", "Ctrl + N", "Ctrl + F", "Alt + F4"], "Ctrl + Shift + N makes a new folder. Ctrl + N opens a new File Explorer window."),
("In File Explorer, what does the address bar show?", ["The path of the folder you're viewing", "Your internet history", "The newest file", "How much disk space is free"], "The address bar shows where you are, such as This PC > Documents > CIS 146."),
("The left side of File Explorer shows drives and folders in a branching tree. What is that area called?", ["Navigation pane", "Details pane", "Status bar", "Ribbon"], "The Navigation pane shows drives and folders in a tree."),
("You paste a copy of Report.docx into the same folder it came from. What does Windows name the new file?", ["Report - Copy.docx", "Report (2).docx", "Report.docx.bak", "Copy of Report.docx"], "Windows adds \" - Copy\" to the name so the two files don't clash."),
("Files in the Recycle Bin are gone for good and can't be restored.", False, "False. The Recycle Bin holds deleted files until you empty it, so you can still restore them."),
("Setting a file's attribute to read-only helps prevent accidental changes.", True, "True. A read-only file can be opened, but changes must be saved under a new name."),
])

M2 = ("Microsoft Office Essentials", 1, "Office", [
("Clicking the File tab in any Office app opens which screen?", ["Backstage view", "Print Preview", "Normal view", "Slide Sorter view"], "Backstage view is where you open, save, print, share and see file info."),
("Which keyboard shortcut opens the Save As dialog in Office on Windows?", ["F12", "F2", "Ctrl + S", "Ctrl + P"], "F12 opens Save As. Ctrl + S saves the current file under its current name."),
("AutoSave is grayed out in a Word document. What is the most likely reason?", ["The file is saved on the computer, not in OneDrive or SharePoint", "The document is too long", "Spell check is turned off", "The Ribbon is collapsed"], "AutoSave works for files stored in OneDrive or SharePoint."),
("A file you downloaded from email opens with a yellow bar and editing is turned off. What feature is this?", ["Protected View", "Read Mode", "Track Changes", "Compatibility Mode"], "Protected View opens files from the internet and other risky places read-only, to keep you safe until you choose Enable Editing."),
("When you click a picture in Word, a new Picture Format tab appears on the Ribbon. What kind of tab is this?", ["A contextual tab", "A hidden tab", "A Backstage tab", "A Quick Access tab"], "Contextual tabs appear only when you select a certain kind of object."),
("What is the small arrow in the corner of some Ribbon groups for?", ["It opens a dialog box with more options for that group", "It collapses the Ribbon", "It undoes the last action", "It closes the app"], "That arrow is the dialog launcher. It opens the full set of options for the group."),
("Which keyboard shortcut closes the current document but leaves the app open?", ["Ctrl + W", "Alt + F4", "Ctrl + Q", "Ctrl + Esc"], "Ctrl + W closes the file. Alt + F4 closes the whole app window."),
("You want to find a command but don't know which tab it's on. What is the fastest way?", ["Type it in the Search box at the top of the window", "Restart the app", "Open the Account page", "Check the status bar"], "The Search box (Alt + Q) finds commands and help topics for you."),
("Which tool is a small set of buttons you can customize and that stays visible whichever Ribbon tab you're on?", ["Quick Access Toolbar", "Status bar", "Mini toolbar", "Navigation pane"], "The Quick Access Toolbar stays put, so it's a good place for commands you use often."),
("After you select text, a small floating toolbar with formatting buttons appears near it. What is it called?", ["Mini toolbar", "Quick Access Toolbar", "Ribbon", "Task pane"], "The Mini toolbar puts common formatting commands right next to your selection."),
("Where do you go to change the Office theme (for example, to Dark Gray) or sign in to a different account?", ["File > Account", "Home > Styles", "View > Zoom", "Insert > Header"], "The Account page in Backstage view controls your sign-in, Office theme and subscription."),
("Saving to OneDrive lets you open the file from another computer or your phone.", True, "True. OneDrive stores the file in the cloud, so any signed-in device can reach it."),
("Where can you see or edit a file's author and title?", ["File > Info, under Properties", "Home > Font", "View > Ruler", "Insert > Text Box"], "File > Info shows the file's properties, such as author, title, size and dates."),
])

M3 = ("Word Ch 1: Getting Started", 2, "Word", [
("Tasha wants to change every \"Mr. Lee\" in a 20-page document to \"Dr. Lee\" in one step. What should she use?", ["Replace (Ctrl + H), then Replace All", "Find (Ctrl + F) on each page", "The Thesaurus", "Undo"], "Replace All swaps every match in one step. Check the results, since it also changes matches you may not have meant."),
("What does pressing Ctrl + F open in Word?", ["The Navigation pane with a search box", "The Font dialog", "The Print screen", "The Clipboard"], "Ctrl + F opens the Navigation pane so you can search and see every match."),
("You want to bold just the word \"urgent\" in a sentence. What's the quickest way to select it?", ["Double-click it", "Single-click it", "Triple-click it", "Right-click it"], "Double-click selects a word, and triple-click selects the whole paragraph."),
("How can you quickly select an entire paragraph?", ["Triple-click inside it", "Double-click inside it", "Press Ctrl + P", "Press Home"], "Triple-clicking inside a paragraph selects all of it."),
("The cursor is right after \"catt\" and you want to remove the extra t. Which key?", ["Backspace", "Delete", "Insert", "End"], "Backspace removes the character to the left, and Delete removes the one to the right."),
("A word has a red wavy underline. What is Word telling you?", ["It may be misspelled", "It may be a grammar mistake", "It has been changed by Track Changes", "It is a hyperlink"], "Red wavy means a possible spelling error. Blue double underline means a possible grammar or style issue."),
("Your name keeps getting flagged as misspelled. Which option stops that in Word and your other Office apps?", ["Add to Dictionary", "Ignore Once", "Change All", "Replace All"], "Add to Dictionary saves the word to your custom dictionary, which the Office apps share."),
("You cut five different items. How do you see and paste any of them?", ["Open the Clipboard pane from the Home tab", "Press Ctrl + Z five times", "Open File > Info", "Use the Navigation pane"], "The Office Clipboard holds up to 24 items and lets you paste any of them, or Paste All."),
("You paste text from a website and want it to match the rest of your document. Which paste option?", ["Keep Text Only", "Keep Source Formatting", "Picture", "Paste Link"], "Keep Text Only drops the website's formatting, so the text takes on your document's look."),
("You want to move a paragraph from page 1 to page 3. Which shortcut takes it off page 1 so you can paste it later?", ["Ctrl + X", "Ctrl + C", "Ctrl + V", "Ctrl + Z"], "Ctrl + X cuts, Ctrl + C copies, and Ctrl + V pastes."),
("Where can you quickly see how many words a document has?", ["The status bar at the bottom of the window", "The Design tab", "The title bar", "The Layout tab"], "The status bar shows the word count. Click it to open the Word Count dialog with pages, characters and more."),
("When text reaches the right margin, Word moves it to the next line by itself. What is this feature called?", ["Word wrap", "AutoFit", "Line spacing", "Hard return"], "Word wrap starts a new line for you. Press Enter only to start a new paragraph."),
("Which simplified view hides headers, footers and page edges so you can focus on the text?", ["Draft view", "Print Layout view", "Read Mode", "Web Layout view"], "Draft view is a simplified layout that hides headers, footers, page edges and drawing objects."),
("The blinking line that shows where your typing will appear is called the cursor (or insertion point).", True, "True. Click anywhere in the text to move it."),
])

M4 = ("Word Ch 2: Formatting Text and Paragraphs", 2, "Word", [
("Which of these fonts is a serif font, with small strokes at the ends of letters?", ["Times New Roman", "Arial", "Calibri", "Verdana"], "Times New Roman, Cambria and Georgia are serif fonts. Arial and Calibri are sans serif."),
("Font size is measured in which unit?", ["Points", "Pixels", "Inches", "Picas"], "Font size is in points, and 72 points equals about one inch."),
("You want text lined up evenly on both the left and right margins, like a newspaper column. Which alignment?", ["Justify", "Center", "Align Right", "Align Left"], "Justify spaces out the words so both edges line up (Ctrl + J)."),
("Which keyboard shortcut centers the selected paragraph?", ["Ctrl + E", "Ctrl + C", "Ctrl + J", "Ctrl + R"], "Ctrl + E centers. Ctrl + L aligns left, Ctrl + R aligns right and Ctrl + J justifies."),
("An instructor wants a paper double-spaced. Which shortcut applies double spacing?", ["Ctrl + 2", "Ctrl + D", "Ctrl + Shift + 2", "Ctrl + 5"], "Ctrl + 2 is double spacing. Ctrl + 1 is single and Ctrl + 5 is 1.5 lines."),
("A works cited entry has its first line at the margin and the rest of the lines pushed in. What kind of indent is that?", ["Hanging indent", "First-line indent", "Right indent", "Negative indent"], "A hanging indent keeps line one at the margin and indents the lines below it."),
("Your document has mystery blank lines. Which command shows paragraph marks and spaces so you can find them?", ["Show/Hide ¶", "Clear All Formatting", "Change Case", "Format Painter"], "Show/Hide (Ctrl + Shift + 8) shows hidden formatting marks, such as ¶ for each paragraph."),
("You formatted one heading perfectly and want three more to match. What is the fastest tool?", ["Format Painter (double-click it to use it several times)", "Copy and paste the text", "Clear All Formatting", "Replace"], "Format Painter copies formatting, not text. Double-clicking it keeps it on until you press Esc."),
("Someone typed a title in ALL CAPS. Which command fixes it without retyping?", ["Change Case", "Clear All Formatting", "Text Highlight Color", "Styles"], "Change Case (or Shift + F3) switches between uppercase, lowercase, Capitalize Each Word and more."),
("Steps for a recipe must be followed in order. Which list type fits best?", ["Numbered list", "Bulleted list", "Multilevel list with no numbers", "Plain paragraphs"], "Use numbers when order matters and bullets when it doesn't."),
("Which command strips the formatting from selected text and returns it to the Normal style?", ["Clear All Formatting", "Undo", "Format Painter", "Cut"], "Clear All Formatting on the Home tab removes fonts, sizes, colors and other formatting."),
("Where do you set exact spacing before and after paragraphs, such as 6 pt?", ["Layout tab, Spacing Before and After boxes", "Insert tab, Text group", "View tab, Show group", "Review tab, Proofing group"], "Layout > Paragraph has Spacing Before and After boxes."),
("Which tab stop lines up a list of prices on their decimal points?", ["Decimal tab", "Left tab", "Center tab", "Bar tab"], "A decimal tab lines up numbers on the decimal point, which suits prices."),
("A style is a saved set of formatting, such as a font, size and spacing, that you apply in one click.", True, "True. Styles like Heading 1 keep a document consistent and also power the table of contents."),
("Pressing Enter at the end of a bulleted item starts the next bullet.", True, "True. Each item needs its own paragraph (a hard return) to get its own bullet. Press Enter twice to end the list."),
])

M5 = ("Word Ch 3: Formatting Documents", 3, "Word", [
("You want a chapter title to start on a new page even if you add text above it later. What should you insert?", ["A page break (Ctrl + Enter)", "Several blank lines", "A column break", "A text box"], "A hard page break always starts a new page. Blank lines move around when you edit."),
("A report needs one page in landscape while the rest stays portrait. What do you need?", ["Section breaks around that page", "A page break", "A watermark", "A new theme"], "Section breaks let each part have its own page settings, such as orientation, margins or headers."),
("On which tab do you add a DRAFT watermark or a page border?", ["Design", "Insert", "Layout", "Review"], "Watermark, Page Color and Page Borders are in the Design tab's Page Background group."),
("What are Word's default margins on all four sides?", ["1 inch", "0.5 inch", "1.25 inches", "2 inches"], "The Normal margin setting is 1 inch on every side."),
("You want the page number on every page except the cover. Which header and footer option helps?", ["Different First Page", "Different Odd & Even Pages", "Link to Previous", "Page Color"], "Different First Page lets the first page have its own header and footer, which can be blank."),
("To print only pages 2, 5 and 9, what goes in the Pages box?", ["2,5,9", "2-9", "2;5;9", "2 5 9"], "Commas separate single pages, and a hyphen means a range. For example, 2-4 prints pages 2, 3 and 4."),
("Which tool adds clickable text that jumps to a website or to another place in the document?", ["Link (hyperlink)", "Bookmark only", "Caption", "Watermark"], "Insert > Link adds a hyperlink to a web page, a file, an email address or a spot in the document."),
("A cover page or a saved block of text you can reuse in any document is called a...", ["Building block", "Section break", "Template", "Style set"], "Building blocks include cover pages, headers, text boxes and Quick Parts."),
("Which of these changes a document's colors, fonts and effects all at once?", ["A theme", "The Format Painter", "Show/Hide", "Line spacing"], "Themes on the Design tab change the whole document's look. A style set changes only fonts and paragraph formatting."),
("Text that repeats at the bottom of every page, such as \"Confidential\", belongs in the...", ["Footer", "Header", "Body", "Margin note"], "Footers sit below the bottom margin, and headers sit above the top margin."),
("You add a date to the header that updates each time the file opens. What is that called?", ["An automatic date stamp (Update automatically)", "A manual date", "A watermark", "A building block"], "In Date & Time, checking Update automatically pulls the date from the computer clock."),
("A newsletter is in two columns. Which break pushes the next text to the top of the second column?", ["Column break", "Page break", "Next Page section break", "Text wrapping break"], "Layout > Breaks > Column ends the current column."),
("A property control, such as Company, fills in the same value everywhere it appears, using the document's properties.", True, "True. Change the property once and every matching control updates."),
("Word inserts a soft page break by itself when text fills a page.", True, "True. Soft breaks move as you edit, while a hard page break stays where you put it."),
])

M6 = ("Word Ch 4: Pictures, Tables and Charts", 3, "Word", [
("You're typing in the last cell of a Word table and need another row. What is the quickest way?", ["Press Tab", "Press Enter", "Press Ctrl + Enter", "Press Esc"], "Tab moves to the next cell, and in the last cell it adds a new row."),
("Two cells in a table header should become one wide cell. Which command?", ["Merge Cells", "Split Cells", "Distribute Columns", "AutoFit Contents"], "Merge Cells joins the selected cells into one. Split Cells does the opposite."),
("All the columns in your table should be exactly the same width. Which command?", ["Distribute Columns", "Merge Cells", "Sort", "Repeat Header Rows"], "Distribute Columns makes the selected columns equal widths."),
("Where do you find table styles, such as banded rows?", ["Table Design tab", "Home tab", "References tab", "Mailings tab"], "The Table Design tab appears when you're in a table and holds the styles gallery and border tools."),
("A picture sits in a line of text and won't move freely. Which button changes how text flows around it?", ["Layout Options", "Alt Text", "Crop", "Compress Pictures"], "Layout Options (or Wrap Text) changes the setting from In Line with Text to Square, Tight and others."),
("How do you resize a picture without stretching it out of shape?", ["Drag a corner sizing handle", "Drag a side handle", "Use the rotation handle", "Change the font size"], "Corner handles keep the picture's proportions. Side handles stretch it."),
("A screen reader user will hear your document read aloud. What should you add to each picture?", ["Alt text describing it", "A border", "A caption only", "A watermark"], "Alt text describes the image for people who can't see it."),
("You want to show a 4-step process as boxes connected by arrows. Which feature fits best?", ["SmartArt", "WordArt", "A table", "A footnote"], "SmartArt makes diagrams like processes, cycles and org charts that you fill in with text."),
("Which kind of graphic is a scalable icon (SVG) that stays sharp at any size?", ["Icons", "Screenshots", "Photos", "Clip art scans"], "Insert > Icons adds SVG graphics that you can recolor and resize without blur."),
("You insert a chart in Word. Where do you type the chart's numbers?", ["In the Excel data window that opens", "In the Word ruler", "In the header", "In the Navigation pane"], "Word charts open a small Excel sheet for their data."),
("Which is better for showing a trend over 12 months: a chart or a table?", ["A chart, such as a line chart", "A table", "A text box", "A bulleted list"], "Charts show patterns and trends at a glance. Tables suit exact values."),
("Where do you sort the rows of a Word table alphabetically?", ["The table Layout tab, Sort button", "Home > Find", "Design > Watermark", "Insert > Shapes"], "The table Layout tab's Data group has Sort."),
("A Quick Style for a picture applies several effects at once, such as a frame, a shadow and a reflection.", True, "True. Picture styles are on the Picture Format tab."),
("Alignment guides are green lines that stay on screen all the time.", False, "False. Alignment guides appear only while you drag an object, to help line it up."),
])

M7 = ("Word Ch 5: Reports and Collaboration", 4, "Word", [
("A table of contents is built from which part of your document?", ["Text that uses heading styles", "Every bold word", "Comments", "Footnotes"], "Word looks for Heading 1, Heading 2 and so on. Text formatted by hand won't show up."),
("You added two new sections after inserting the table of contents. What should you do?", ["Click Update Table", "Delete it and type it by hand", "Nothing, because it updates instantly", "Press Ctrl + Z"], "A table of contents doesn't update itself. Click it and choose Update Table, or go to References > Update Table."),
("Where does a footnote appear?", ["At the bottom of the same page", "At the end of the document", "In the header", "In a comment balloon"], "Footnotes appear at the bottom of the page and endnotes at the end of the document. Both are on the References tab."),
("Your instructor wants citations in APA. Where do you choose that?", ["References tab, Style box", "Home tab, Styles gallery", "Design tab, Themes", "Layout tab, Margins"], "The Style box in the Citations & Bibliography group sets the reference style, such as APA, MLA or Chicago."),
("Which tool keeps track of all the sources you've entered so you can reuse them?", ["Source Manager", "Navigation pane", "Clipboard", "Researcher"], "Manage Sources opens the Source Manager, which keeps a master list of your sources."),
("You need each chart labeled \"Figure 1\", \"Figure 2\" and so on, numbered automatically. What do you insert?", ["Captions", "Footnotes", "Comments", "Bookmarks"], "Insert Caption (on the References tab) numbers figures and tables and renumbers them when they move."),
("An editor wants to see every change you make to a paper. Which feature should be on?", ["Track Changes", "AutoCorrect", "Read Mode", "Protected View"], "Track Changes (on the Review tab, or Ctrl + Shift + E) marks insertions, deletions and formatting changes."),
("You disagree with an edit your teammate tracked. What do you click?", ["Reject", "Accept", "New Comment", "Next"], "Reject undoes that tracked change. Accept keeps it and removes the markup."),
("How do you leave a note for a reviewer that won't print as part of the paper?", ["Add a comment", "Add a footnote", "Type it in red", "Insert a text box"], "Comments sit in the margin and aren't part of the final text."),
("You keep typing \"teh\". Which feature can fix it automatically as you type?", ["AutoCorrect", "Thesaurus", "Find", "Word Count"], "AutoCorrect replaces common typos as you type, and you can add your own entries."),
("You've used \"important\" four times in one paragraph. Which tool suggests other words?", ["Thesaurus (Shift + F7)", "Spelling", "AutoCorrect", "Researcher"], "The Thesaurus lists synonyms. It's on the Review tab in the Proofing group."),
("Which view is best for reading a document on a tablet, with columns that fit the screen?", ["Read Mode", "Draft", "Outline", "Print Layout"], "Read Mode hides the Ribbon and reflows the text for easy reading."),
("What fills the space between a chapter name and its page number with dots?", ["A tab leader", "A border", "A text box", "A watermark"], "Tab leaders put dots, dashes or a line before a tab stop, as in a table of contents."),
("You can lock Track Changes with a password so reviewers can't turn it off.", True, "True. Review > Track Changes > Lock Tracking."),
])
