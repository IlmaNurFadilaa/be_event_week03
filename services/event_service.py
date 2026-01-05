from repositories import event_repo

# Mengambil semua data event dari repository
def get_all_events():           
    return event_repo.get_all()

# Mencari event spesifik berdasarkan ID
def get_event_by_id(event_id: int):
    return event_repo.find_by_id(event_id)

# Memvalidasi data input dan menambahkan event baru
def create_new_event(event_data: dict):
    # 1. Validasi Judul (Wajib)
    if not event_data.get('title'):
        raise Exception("Judul event (title) wajib diisi!")
    
    # 2. Validasi Penyelenggara (Wajib - Sesuai Spec)
    if not event_data.get('organizer'):
        raise Exception("Penyelenggara (organizer) wajib diisi!")

    # 3. Validasi Tanggal (Wajib)
    if not event_data.get('date'):
        raise Exception("Tanggal event (date) wajib diisi!")

    # 4. Validasi Lokasi (Wajib & Minimal 3 huruf)
    location = event_data.get('location', '')
    if not location or len(location) < 3:
        raise Exception("Lokasi minimal harus 3 huruf!")

        
    # Jika semua lolos, simpan ke database
    return event_repo.add_event(event_data)

# Menghapus event dengan mengecek ketersediaan data terlebih dahulu
def delete_event_by_id(id: int):
    # Pastikan data ada sebelum dihapus (Defensive Programming)
    event = event_repo.find_by_id(id)
    if not event:
        return False # Indikasi data tidak ditemukan
        
    return event_repo.remove_event(id)