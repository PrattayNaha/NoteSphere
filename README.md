# 📋Note Sphere

A modern, multi-purpose note-taking and productivity web app built with Django.  
Note Sphere lets you create, organize, and manage notes with cover photos, rich text editing, and multiple page types (To-Do, Project Planner, Journal, Reading List, Job Applications Tracker).

---

## 🕹Features

- **User Authentication:** Sign up, log in, and manage your profile.
- **Rich Text Notes:** Write notes with formatting using CKEditor 5.
- **Cover Photos:** Add, preview, and remove cover images for each note.
- **Multiple Page Types:** Organize notes as To-Do lists, projects, journals, reading lists, or job trackers.
- **Responsive UI:** Clean, modern interface with sidebar navigation.
- **Image Uploads:** Upload and display images for notes (cover photos).
- **Recent Notes:** Quick access to recently viewed or edited notes.
- **Delete Notes:** Remove notes with a single click.
- **Logout:** Securely log out from your account.

---

## Screenshots

<img width="1366" height="681" alt="image" src="https://github.com/user-attachments/assets/8445180c-5aa4-4a33-96a9-cddd98818d98" />


---

## Getting Started

### 1. Clone the Repository

```sh
git clone https://github.com/yourusername/notesphere.git
cd notesphere
```

### 2. Install Dependencies

```sh
pip install -r requirements.txt
```

### 3. Apply Migrations

```sh
python manage.py migrate
```

### 4. Create a Superuser (optional)

```sh
python manage.py createsuperuser
```

### 5. Run the Development Server

```sh
python manage.py runserver
```

Visit [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

---

## Project Structure

```
to_do_list/
├── Notesphere/           # Main app (models, views, forms)
├── static/               # Static files (CSS, icons)
├── templates/            # HTML templates
├── media/                # Uploaded cover images (created at runtime)
├── todolistm/            # Project settings
├── db.sqlite3            # SQLite database
└── manage.py
```

---

## Key Files

- **models.py:** Defines `Note` (with cover photo), `Profile`.
- **forms.py:** Handles note creation/editing, including cover photo upload.
- **views.py:** All main logic for notes, authentication, and file handling.
- **note_form.html:** The main note creation/editing template, with cover photo UI.
- **settings.py:** Configured for static/media files and CKEditor.

---

## Cover Photo Feature

- **Add a Cover:** Click "Choose image" to upload a cover photo for your note.
- **Preview:** Instantly preview the selected image before saving.
- **Remove:** Click "Remove cover" to delete the cover photo from the note.
- **Persistence:** Cover photos are saved in `media/cover_images/` and displayed when editing or viewing notes.

---

## Customization

- **Page Types:** Easily add more page types in `models.py` (`PAGE_TYPE_CHOICES`).
- **Styling:** Modify `static/note.css` and `static/style.css` for custom themes.
- **Rich Text:** CKEditor 5 is fully configurable via `settings.py`.

---

## Development Notes

- **Media Files:** Make sure `media/` is writable. In development, media files are served automatically.
- **Static Files:** Place your CSS, JS, and icons in the `static/` directory.
- **Security:** Do not use `DEBUG=True` in production. Set up proper `ALLOWED_HOSTS` and static/media serving.

---

## License

MIT License

---

## Credits

- Built with [Django](https://www.djangoproject.com/) and [CKEditor 5](https://ckeditor.com/ckeditor-5/).
- Icons from [Font Awesome](https://fontawesome.com/) and custom PNGs.

---

## Contributing

Pull requests and issues are welcome! Please open an issue to discuss your ideas or report bugs.

---

**Enjoy using Note Sphere for all your productivity and note-taking needs!**
