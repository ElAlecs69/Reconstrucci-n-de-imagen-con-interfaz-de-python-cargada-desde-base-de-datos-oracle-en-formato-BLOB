import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import io
import oracledb


def fetch_blob(conn_params, query, params=None):
	conn = None
	cur = None
	try:
		conn = oracledb.connect(**conn_params)
		cur = conn.cursor()
		if params:
			cur.execute(query, params)
		else:
			cur.execute(query)
		row = cur.fetchone()
		if not row:
			return None
		blob = row[0]
		if blob is None:
			return None
		if hasattr(blob, 'read'):
			data = blob.read()
		elif isinstance(blob, (bytes, bytearray)):
			data = bytes(blob)
		else:
			data = bytes(blob)
		return data
	finally:
		try:
			if cur:
				cur.close()
		except Exception:
			pass
		try:
			if conn:
				conn.close()
		except Exception:
			pass


class OracleImageLoader(tk.Tk):
	def __init__(self):
		super().__init__()
		self.title('Interfaz - Cargar imágenes BLOB desde Oracle')
		self.geometry('800x600')

		frm = ttk.Frame(self, padding=10)
		frm.pack(fill=tk.BOTH, expand=True)

		# Conexión
		ttk.Label(frm, text='Usuario:').grid(row=0, column=0, sticky=tk.W)
		self.ent_user = ttk.Entry(frm)
		self.ent_user.grid(row=0, column=1, sticky=tk.EW)

		ttk.Label(frm, text='Contraseña:').grid(row=1, column=0, sticky=tk.W)
		self.ent_pwd = ttk.Entry(frm, show='*')
		self.ent_pwd.grid(row=1, column=1, sticky=tk.EW)

		ttk.Label(frm, text='DSN (host:port/service):').grid(row=2, column=0, sticky=tk.W)
		self.ent_dsn = ttk.Entry(frm)
		self.ent_dsn.grid(row=2, column=1, sticky=tk.EW)

		# Query
		ttk.Label(frm, text='SQL (debe devolver el BLOB en la primera columna):').grid(row=3, column=0, columnspan=2, sticky=tk.W)
		self.txt_query = tk.Text(frm, height=3)
		self.txt_query.insert('1.0', "SELECT image_blob FROM my_table WHERE id = :id")
		self.txt_query.grid(row=4, column=0, columnspan=2, sticky=tk.EW)

		ttk.Label(frm, text='Parámetro id:').grid(row=5, column=0, sticky=tk.W)
		self.ent_id = ttk.Entry(frm)
		self.ent_id.grid(row=5, column=1, sticky=tk.EW)

		btn_frame = ttk.Frame(frm)
		btn_frame.grid(row=6, column=0, columnspan=2, pady=8)

		self.btn_fetch = ttk.Button(btn_frame, text='Cargar desde DB', command=self.load_from_db)
		self.btn_fetch.pack(side=tk.LEFT, padx=4)

		self.btn_save = ttk.Button(btn_frame, text='Guardar imagen...', command=self.save_image, state=tk.DISABLED)
		self.btn_save.pack(side=tk.LEFT, padx=4)

		self.btn_load_file = ttk.Button(btn_frame, text='Probar desde archivo', command=self.load_from_file)
		self.btn_load_file.pack(side=tk.LEFT, padx=4)

		# Imagen
		self.lbl_image = ttk.Label(frm)
		self.lbl_image.grid(row=7, column=0, columnspan=2, sticky=tk.NSEW)

		frm.columnconfigure(1, weight=1)
		frm.rowconfigure(7, weight=1)

		self.current_image_bytes = None

	def load_from_db(self):
		import tkinter as tk
		from tkinter import ttk, messagebox, filedialog
		from PIL import Image, ImageTk
		import io
		import oracledb


		def fetch_blob(conn_params, query, params=None):
			conn = None
			cur = None
			try:
				conn = oracledb.connect(**conn_params)
				cur = conn.cursor()
				if params:
					cur.execute(query, params)
				else:
					cur.execute(query)
				row = cur.fetchone()
				if not row:
					return None
				blob = row[0]
				if blob is None:
					return None
				if hasattr(blob, 'read'):
					data = blob.read()
				elif isinstance(blob, (bytes, bytearray)):
					data = bytes(blob)
				else:
					data = bytes(blob)
				return data
			finally:
				try:
					if cur:
						cur.close()
				except Exception:
					pass
				try:
					if conn:
						conn.close()
				except Exception:
					pass


		def list_images(conn_params):
			conn = None
			cur = None
			try:
				conn = oracledb.connect(**conn_params)
				cur = conn.cursor()
				cur.execute("SELECT id, nombre, mime_type, url_origen, fecha_subida FROM imagenes_url ORDER BY fecha_subida DESC")
				rows = cur.fetchall()
				return rows
			finally:
				try:
					if cur:
						cur.close()
				except Exception:
					pass
				try:
					if conn:
						conn.close()
				except Exception:
					pass


		class OracleImageLoader(tk.Tk):
			def __init__(self):
				super().__init__()
				self.title('Interfaz - Imágenes desde imagenes_url')
				self.geometry('1000x650')

				top = ttk.Frame(self, padding=8)
				top.pack(fill=tk.X)

				ttk.Label(top, text='Usuario:').grid(row=0, column=0, sticky=tk.W)
				self.ent_user = ttk.Entry(top, width=20)
				self.ent_user.grid(row=0, column=1, padx=4)

				ttk.Label(top, text='Contraseña:').grid(row=0, column=2, sticky=tk.W)
				self.ent_pwd = ttk.Entry(top, show='*', width=20)
				self.ent_pwd.grid(row=0, column=3, padx=4)

				ttk.Label(top, text='DSN:').grid(row=0, column=4, sticky=tk.W)
				self.ent_dsn = ttk.Entry(top, width=30)
				self.ent_dsn.grid(row=0, column=5, padx=4)

				btn_refresh = ttk.Button(top, text='Listar imágenes en DB', command=self.refresh_list)
				btn_refresh.grid(row=0, column=6, padx=6)

				btn_show = ttk.Button(top, text='Mostrar seleccionado', command=self.show_selected)
				btn_show.grid(row=0, column=7, padx=6)

				btn_save = ttk.Button(top, text='Guardar seleccionado', command=self.save_selected)
				btn_save.grid(row=0, column=8, padx=6)

				# Main pane: left list, right image
				main = ttk.Frame(self, padding=8)
				main.pack(fill=tk.BOTH, expand=True)

				self.tree = ttk.Treeview(main, columns=('id', 'nombre', 'mime', 'url'), show='headings', selectmode='browse')
				self.tree.heading('id', text='ID')
				self.tree.heading('nombre', text='Nombre')
				self.tree.heading('mime', text='MIME')
				self.tree.heading('url', text='URL origen')
				self.tree.column('id', width=60, anchor=tk.CENTER)
				self.tree.column('nombre', width=200)
				self.tree.column('mime', width=120)
				self.tree.column('url', width=340)
				self.tree.bind('<Double-1>', lambda e: self.show_selected())

				vsb = ttk.Scrollbar(main, orient='vertical', command=self.tree.yview)
				self.tree.configure(yscroll=vsb.set)

				left = ttk.Frame(main)
				left.pack(side=tk.LEFT, fill=tk.BOTH, expand=False)
				self.tree.pack(in_=left, side=tk.LEFT, fill=tk.BOTH, expand=True)
				vsb.pack(in_=left, side=tk.RIGHT, fill=tk.Y)

				# Right: image display
				right = ttk.Frame(main)
				right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)

				self.lbl_image = ttk.Label(right)
				self.lbl_image.pack(fill=tk.BOTH, expand=True)

				self.current_image_bytes = None
				self.conn_params_cache = None

			def _get_conn_params(self):
				user = self.ent_user.get().strip()
				pwd = self.ent_pwd.get()
				dsn = self.ent_dsn.get().strip()
				if not (user and pwd and dsn):
					raise ValueError('Rellene Usuario, Contraseña y DSN')
				return {'user': user, 'password': pwd, 'dsn': dsn}

			def refresh_list(self):
				try:
					conn_params = self._get_conn_params()
				except Exception as e:
					messagebox.showwarning('Faltan datos', str(e))
					return
				try:
					rows = list_images(conn_params)
				except Exception as e:
					messagebox.showerror('Error', f'No se pudo listar imágenes: {e}')
					return
				self.tree.delete(*self.tree.get_children())
				for r in rows:
					_id, nombre, mime, url, fecha = r
					self.tree.insert('', tk.END, values=(_id, nombre, mime or '', url or ''))
				self.conn_params_cache = conn_params

			def show_selected(self):
				sel = self.tree.selection()
				if not sel:
					messagebox.showinfo('Seleccionar', 'Seleccione una imagen de la lista.')
					return
				item = self.tree.item(sel[0])
				img_id = item['values'][0]
				try:
					if not self.conn_params_cache:
						self.conn_params_cache = self._get_conn_params()
				except Exception as e:
					messagebox.showwarning('Faltan datos', str(e))
					return
				try:
					data = fetch_blob(self.conn_params_cache, 'SELECT archivo FROM imagenes_url WHERE id = :id', params={'id': img_id})
					if not data:
						messagebox.showinfo('Sin datos', 'El registro no contiene un BLOB.')
						return
					self.current_image_bytes = data
					self.show_image_from_bytes(data)
				except Exception as e:
					messagebox.showerror('Error', f'No se pudo obtener imagen: {e}')

			def show_image_from_bytes(self, data):
				try:
					im = Image.open(io.BytesIO(data))
				except Exception as e:
					messagebox.showerror('Error', f'Los bytes no son una imagen válida: {e}')
					return
				im.thumbnail((720, 600))
				self.photo = ImageTk.PhotoImage(im)
				self.lbl_image.config(image=self.photo)

			def save_selected(self):
				if not self.current_image_bytes:
					messagebox.showinfo('Nada', 'No hay imagen cargada. Haga doble clic en una fila o pulse "Mostrar seleccionado".')
					return
				fpath = filedialog.asksaveasfilename(defaultextension='.png', filetypes=[('PNG','*.png'),('JPEG','*.jpg;*.jpeg'),('Todos','*.*')])
				if not fpath:
					return
				try:
					with open(fpath, 'wb') as f:
						f.write(self.current_image_bytes)
					messagebox.showinfo('Guardado', f'Imagen guardada en {fpath}')
				except Exception as e:
					messagebox.showerror('Error', f'No se pudo guardar: {e}')


		if __name__ == '__main__':
			app = OracleImageLoader()
			app.mainloop()

