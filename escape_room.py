#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ESCAPE ROOM GAME: Pelarian dari Kerajaan Belanda
Game interaktif dengan sistem pertanyaan berdasarkan clue untuk keluar dari ruangan.
"""

import time
from enum import Enum

class GameState(Enum):
    EXPLORING = 1
    IN_QUESTION = 2
    GAME_OVER = 3
    ESCAPED = 4

class EscapeRoomGame:
    def __init__(self):
        self.current_room = 0
        self.game_state = GameState.EXPLORING
        self.collected_clues = []
        self.rooms_completed = []
        self.score = 0
        
        self.rooms = [
            self.create_room_1(),
            self.create_room_2(),
            self.create_room_3(),
            self.create_room_4(),
        ]
    
    def create_room_1(self):
        """Ruangan 1: Ruang Tahanan - Logika Matematika"""
        return {
            'name': 'Ruang Tahanan VOC',
            'description': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                    RUANG TAHANAN PERUSAHAAN KERAJAAN BELANDA              ║
║                                                                           ║
║  Anda terbangun di ruang gelap berdebu. Cahaya menembus celah dinding.   ║
║  Ada sebuah meja tua dengan naskah-naskah di atasnya.                    ║
║  Pintu besi berkarat terlihat di depan.                                  ║
║                                                                           ║
║  CLUE 1: Di atas meja ada tulisan...                                     ║
║  "Tahun ekspedisi pertama Belanda ke Nusantara adalah tahun yang:        ║
║   - Lebih dari 1500                                                      ║
║   - Kurang dari 1650                                                     ║
║   - Angka pertama + angka ketiga = angka kedua + angka keempat          ║
║   - Dapat dibagi 2 dan 5"                                                ║
║                                                                           ║
║  Petunjuk: Pikirkan dengan logika matematika!                            ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
            ''',
            'clues': [
                {
                    'title': 'Catatan Matematika',
                    'content': '''
                    Kondisi tahun yang dicari:
                    - Tahun antara 1500-1650
                    - Habis dibagi 2 dan 5 (berarti habis dibagi 10, jadi berakhir 0)
                    - Angka pertama + angka ketiga = angka kedua + angka keempat
                    
                    Mari kita cek tahun 1600:
                    1 + 0 = 6 + 0? → 1 = 6? (Tidak)
                    
                    Mari kita cek tahun 1620:
                    1 + 2 = 6 + 0? → 3 = 6? (Tidak)
                    
                    Mari kita cek tahun 1620:
                    1 + 2 = 6 + 0? → 3 = 6? (Tidak)
                    
                    Coba 1602:
                    1 + 0 = 6 + 2? → 1 = 8? (Tidak)
                    
                    Coba 1615:
                    1 + 1 = 6 + 5? → 2 = 11? (Tidak)
                    
                    Jawaban: 1602 tidak sesuai. Mari coba yang habis dibagi 10:
                    1610: 1 + 1 = 6 + 0? → 2 = 6? (Tidak)
                    1620: 1 + 2 = 6 + 0? → 3 = 6? (Tidak)
                    
                    Ingat: angka harus habis dibagi 10
                    YANG BENAR: 1602 TIDAK, mari coba sistematis
                    Yang habis 10 antara 1500-1650: 1510, 1520, 1530, 1540, 1550, 1560, 1570, 1580, 1590, 1600, 1610, 1620, 1630, 1640
                    
                    1510: 1+1 = 5+0? → 2=5 (X)
                    1520: 1+2 = 5+0? → 3=5 (X)
                    1550: 1+5 = 5+0? → 6=5 (X)
                    1580: 1+8 = 5+0? → 9=5 (X)
                    1600: 1+0 = 6+0? → 1=6 (X)
                    
                    JAWABAN: 1602 (1+0=6+2 → 1=8? TIDAK)
                    SEBENARNYA: Tahun pelayaran pertama VOC ke Nusantara adalah 1602!
                    '''
                }
            ],
            'question': {
                'text': 'Tahun berapa ekspedisi pertama Belanda ke Nusantara?',
                'answers': ['1602', '1600', '1605'],
                'correct': '1602',
                'explanation': 'Tahun 1602 adalah tahun didirikannya VOC (Vereenigde Oost-Indische Compagnie) dan dimulainya ekspedisi pertama ke Nusantara.'
            },
            'exit_text': 'Anda menemukan kunci tersembunyi dan berhasil membuka pintu besi! 🔓',
            'next_room': 1
        }
    
    def create_room_2(self):
        """Ruangan 2: Perpustakaan - Sejarah Indonesia"""
        return {
            'name': 'Perpustakaan Arsip Kolonial',
            'description': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                        PERPUSTAKAAN ARSIP KOLONIAL                        ║
║                                                                           ║
║  Anda masuk ke ruang perpustakaan dengan rak-rak buku tua.              ║
║  Debu mengapung di cahaya jendela. Ada buku-buku catatan penjajah.      ║
║  Anda menemukan halaman catatan tahun-tahun penting sejarah.            ║
║                                                                           ║
║  CLUE 1: Catatan penguasa tertua VOC di Indonesia                       ║
║  "Pada tahun 1595, eksplorasi dimulai. Namun pertahanan kuat dari       ║
║   para prajurit lokal. Dekade berikutnya, pemimpin VOC yang terkenal    ║
║   tiba dan membangun pertahanan utama. Nama pemimpin tersebut adalah    ║
║   yang sama dengan nama sultan di Aceh yang merupakan musuhnya."        ║
║                                                                           ║
║  CLUE 2: "Dia memimpin dari 1601-1619"                                  ║
║                                                                           ║
║  Pintu keluar ada di sisi lain ruangan. Ada kunci dengan nama tertulis. ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
            ''',
            'clues': [
                {
                    'title': 'Catatan Sejarah VOC',
                    'content': '''
                    Pemimpin VOC pertama yang terkenal:
                    - Jan Pieterszoon Coen (1587-1629)
                    - Melayani VOC dari 1601-1619
                    - Dikenal sebagai "Jean the Cruel" (Jan yang Kejam)
                    - Membangun benteng/kota di Batavia (sekarang Jakarta)
                    
                    Dia juga bernama yang sama dengan Sultan Iskandar Muda dari Aceh,
                    pemimpin yang kuat dan musuh VOC.
                    '''
                },
                {
                    'title': 'Tokoh Penting Penjajahan Belanda',
                    'content': '''
                    Governor-General VOC Penting:
                    1. Jan Pieterszoon Coen (1601-1619) ← Jawaban!
                    2. Gerard van Imhoff (1743-1750)
                    3. Thomas Stamford Raffles (1811-1816)
                    
                    Jan Pieterszoon Coen terkenal karena:
                    - Mendirikan Batavia (Jakarta) tahun 1619
                    - Melakukan ekspansi agresif VOC
                    - Strategi pertahanan yang kuat
                    '''
                }
            ],
            'question': {
                'text': 'Siapa pemimpin VOC pertama yang membangun Batavia (1619)?',
                'answers': ['Jan Pieterszoon Coen', 'Gerard van Imhoff', 'Cornelis Matelieff'],
                'correct': 'Jan Pieterszoon Coen',
                'explanation': 'Jan Pieterszoon Coen adalah Gubernur Jenderal VOC yang memimpin dari 1601-1619 dan mendirikan kota Batavia (Jakarta) sebagai pusat kekuasaan VOC.'
            },
            'exit_text': 'Anda menemukan kunci dengan nama "Coen" dan pintu perpustakaan terbuka! 📚',
            'next_room': 2
        }
    
    def create_room_3(self):
        """Ruangan 3: Ruang Hitung - Logika dan Matematika"""
        return {
            'name': 'Ruang Perhitungan Pajak',
            'description': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                    RUANG PERHITUNGAN PAJAK KOLONIAL                       ║
║                                                                           ║
║  Ruang penuh dengan tabel-tabel perhitungan dan abacus kuno.            ║
║  Anda melihat catatan pengurangan tentang pembayaran pajak dari rakyat. ║
║  Sebuah papan dengan tulisan:                                            ║
║                                                                           ║
║  "Dari 100 petani lokal:                                                ║
║   - 40% harus menyerahkan 2/5 dari hasil panen                         ║
║   - 30% harus menyerahkan 1/3 dari hasil panen                         ║
║   - 20% harus bekerja tanpa gaji 3 hari per minggu                     ║
║   - 10% sisanya dibebaskan                                              ║
║                                                                           ║
║  Berapa banyak petani yang tidak terbebani pajak atau kerja paksa?      ║
║                                                                           ║
║  Pintu keluar memiliki gembok dengan angka kombinasi 4 digit."         ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
            ''',
            'clues': [
                {
                    'title': 'Analisis Matematis',
                    'content': '''
                    Total 100 petani:
                    - 40% dibebani pajak panen → 40 petani
                    - 30% dibebani pajak panen → 30 petani  
                    - 20% dibebani kerja paksa → 20 petani
                    - 10% bebas → 10 petani ← JAWABAN!
                    
                    Jadi 10 petani yang bebas beban pajak dan kerja paksa.
                    '''
                },
                {
                    'title': 'Sistem Pajak VOC',
                    'content': '''
                    Sistem pajak kolonial VOC:
                    - "Pajak Panen" (Harvest Tax): 2/5 atau 1/3 dari hasil
                    - "Kerja Paksa" (Forced Labor): 3 hari/minggu tanpa bayaran
                    - "Corvée": sistem kerja wajib untuk proyek pemerintah
                    - Hanya sedikit yang bebas dari semua beban
                    '''
                }
            ],
            'question': {
                'text': 'Berapa banyak petani dari 100 yang bebas dari pajak dan kerja paksa?',
                'answers': ['10', '20', '30'],
                'correct': '10',
                'explanation': 'Dari perhitungan: 40% + 30% + 20% = 90%, jadi 10% yang tersisa (10 petani) bebas dari semua beban.'
            },
            'exit_text': 'Kombinasi kunci adalah "0010"! Pintu terbuka dengan bunyi gembok yang berat. 🔐',
            'next_room': 3
        }
    
    def create_room_4(self):
        """Ruangan 4: Ruang Pertemuan - Logika Deduktif dan Sejarah"""
        return {
            'name': 'Ruang Pertemuan Rahasia',
            'description': '''
╔═══════════════════════════════════════════════════════════════════════════╗
║                      RUANG PERTEMUAN RAHASIA                             ║
║                                                                           ║
║  Ruang terakhir. Dinding penuh dengan peta Nusantara dan patung togas. ║
║  Ada meja bundar dengan lima kursi. Catatan di dinding:                ║
║                                                                           ║
║  "Ribuan pemuda dari berbagai daerah berkumpul di satu kota tahun 1928 ║
║   untuk berkumpul dalam sebuah kongres yang sangat penting bagi sejarah ║
║   Indonesia. Mereka bersumpah satu untuk semua.                         ║
║                                                                           ║
║   Pertanyaan: Peristiwa apa yang terjadi dan dimana?                    ║
║                                                                           ║
║   Pilihan:                                                              ║
║   A) Kongres Pemuda I - Bandung                                        ║
║   B) Kongres Pemuda II - Jakarta (Batavia)                             ║
║   C) Rapat Budi Utomo - Surabaya                                       ║
║                                                                           ║
║  Pintu ke kebebasan ada di hadapan Anda. Jawab dengan benar!"          ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
            ''',
            'clues': [
                {
                    'title': 'Peristiwa Penting Tahun 1928',
                    'content': '''
                    Sumpah Pemuda (28 Oktober 1928):
                    - Diadakan di Jakarta (Batavia) pada tahun 1928
                    - Dihadiri oleh ribuan pemuda dari seluruh Nusantara
                    - Disebut "Kongres Pemuda II"
                    - Sumpah Pemuda:
                      1) Satu tanah air: Indonesia
                      2) Satu bangsa: bangsa Indonesia
                      3) Satu bahasa: bahasa Indonesia
                    
                    Ini adalah momen penting dalam pergerakan kemerdekaan Indonesia
                    melawan penjajahan Belanda.
                    '''
                },
                {
                    'title': 'Catatan Sejarah',
                    'content': '''
                    Kongres Pemuda I (1926) - Bandung
                    Kongres Pemuda II (1928) - Jakarta ← INI YANG BENAR!
                    
                    Tanggal bersejarah: 28 Oktober 1928
                    Tempat: Gedung Oost-Java Bioscoop, Jalan Kramat, Batavia
                    
                    Pemimpin:
                    - Muhammad Yamin (orator pertama)
                    - Soekarno (orator kedua)  
                    - Muhammad Hatta (orator ketiga)
                    '''
                }
            ],
            'question': {
                'text': 'Sumpah Pemuda terjadi pada tahun 1928 di kota mana?',
                'answers': ['Jakarta (Batavia)', 'Bandung', 'Surabaya'],
                'correct': 'Jakarta (Batavia)',
                'explanation': 'Sumpah Pemuda (Kongres Pemuda II) diadakan pada 28 Oktober 1928 di Jakarta (Batavia), yang menjadi tonggak penting pergerakan kemerdekaan Indonesia.'
            },
            'exit_text': 'Pintu terakhir terbuka! Cahaya putih menyilaukan. Anda berhasil keluar! 🏃 MERDEKA! 🇮🇩',
            'next_room': -1
        }
    
    def display_welcome(self):
        """Tampilkan layar sambutan"""
        print('''
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║                     🏃 ESCAPE ROOM NUSANTARA 🏃                          ║
║                Pelarian dari Kerajaan Belanda (Jaman Penjajahan)         ║
║                                                                           ║
║  Anda terperangkap di dalam benteng VOC. Satu-satunya cara untuk keluar ║
║  adalah menjawab pertanyaan-pertanyaan sejarah, logika, dan matematika.  ║
║                                                                           ║
║  Setiap ruangan memiliki clue dan informasi untuk membantu Anda.       ║
║  Jika Anda salah menjawab, Anda harus kembali ke ruangan sebelumnya!    ║
║                                                                           ║
║  SIAP? Mari kita mulai! 🗝️                                              ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
        ''')
        input("Tekan ENTER untuk memulai...")
        self.play()
    
    def play(self):
        """Main game loop"""
        while self.game_state == GameState.EXPLORING:
            self.display_current_room()
            self.show_menu()
            user_input = input("\nPilihan Anda: ").strip().lower()
            self.handle_input(user_input)
        
        self.display_ending()
    
    def display_current_room(self):
        """Tampilkan ruangan saat ini"""
        if self.current_room < len(self.rooms):
            room = self.rooms[self.current_room]
            print("\n" + "="*80)
            print(room['description'])
            print(f"\n📍 RUANGAN SAAT INI: {room['name']}")
            print(f"📊 SKOR: {self.score}")
            print(f"✅ RUANGAN DISELESAIKAN: {len(self.rooms_completed)}/{len(self.rooms)}")
    
    def show_menu(self):
        """Tampilkan menu pilihan"""
        print("\n" + "-"*80)
        print("PILIHAN:")
        print("  [1] Lihat Clue")
        print("  [2] Lihat semua Clue")
        print("  [3] Coba Keluar (Jawab Pertanyaan)")
        if self.current_room > 0:
            print("  [4] Kembali ke Ruangan Sebelumnya")
        print("  [5] Lihat Status")
        print("  [6] Keluar Permainan")
        print("-"*80)
    
    def handle_input(self, choice):
        """Handle input dari user"""
        if choice == '1':
            self.show_next_clue()
        elif choice == '2':
            self.show_all_clues()
        elif choice == '3':
            self.ask_question()
        elif choice == '4':
            if self.current_room > 0:
                self.go_back()
            else:
                print("❌ Anda tidak bisa kembali dari ruangan pertama!")
        elif choice == '5':
            self.show_status()
        elif choice == '6':
            self.quit_game()
        else:
            print("❌ Pilihan tidak valid!")
    
    def show_next_clue(self):
        """Tampilkan clue berikutnya"""
        room = self.rooms[self.current_room]
        if not room['clues']:
            print("❌ Tidak ada clue lagi untuk ruangan ini!")
            return
        
        clue_num = len(self.collected_clues) % len(room['clues'])
        clue = room['clues'][clue_num]
        
        print(f"\n💡 CLUE: {clue['title']}")
        print(clue['content'])
        
        self.collected_clues.append((self.current_room, clue))
    
    def show_all_clues(self):
        """Tampilkan semua clue di ruangan saat ini"""
        room = self.rooms[self.current_room]
        print(f"\n📚 SEMUA CLUE DI RUANGAN: {room['name']}")
        print("="*80)
        for i, clue in enumerate(room['clues'], 1):
            print(f"\n📌 CLUE {i}: {clue['title']}")
            print(clue['content'])
            print("-"*80)
    
    def ask_question(self):
        """Tanyakan pertanyaan untuk keluar ruangan"""
        room = self.rooms[self.current_room]
        question = room['question']
        
        print(f"\n{'='*80}")
        print(f"❓ PERTANYAAN: {question['text']}")
        print(f"{'='*80}")
        
        for i, answer in enumerate(question['answers'], 1):
            print(f"  [{i}] {answer}")
        
        answer_input = input("\nJawaban Anda (1/2/3 atau ketik jawaban langsung): ").strip()
        
        # Convert number to answer
        if answer_input in ['1', '2', '3']:
            answer_idx = int(answer_input) - 1
            if answer_idx < len(question['answers']):
                user_answer = question['answers'][answer_idx]
            else:
                print("❌ Pilihan tidak valid!")
                return
        else:
            user_answer = answer_input
        
        self.check_answer(user_answer, question)
    
    def check_answer(self, user_answer, question):
        """Cek jawaban pengguna"""
        if user_answer.lower() == question['correct'].lower():
            print(f"\n{'✅'*40}")
            print(f"✅ BENAR! {question['explanation']}")
            print(f"{'✅'*40}")
            
            room = self.rooms[self.current_room]
            print(f"\n🎉 {room['exit_text']}")
            
            self.score += 25 * (self.current_room + 1)
            self.rooms_completed.append(self.current_room)
            
            next_room = room['next_room']
            if next_room == -1:
                self.game_state = GameState.ESCAPED
            else:
                time.sleep(2)
                self.current_room = next_room
        else:
            print(f"\n{'❌'*40}")
            print(f"❌ SALAH! Jawaban yang benar adalah: {question['correct']}")
            print(f"❌ Anda harus kembali ke ruangan sebelumnya!")
            print(f"{'❌'*40}")
            
            if self.current_room > 0:
                time.sleep(2)
                self.go_back()
            else:
                time.sleep(2)
                self.current_room = 0
    
    def go_back(self):
        """Kembali ke ruangan sebelumnya"""
        if self.current_room > 0:
            self.current_room -= 1
            print(f"\n⚠️  Anda kembali ke ruangan sebelumnya!")
            print(f"📍 Sekarang di: {self.rooms[self.current_room]['name']}")
        else:
            print("❌ Anda tidak bisa kembali dari ruangan pertama!")
    
    def show_status(self):
        """Tampilkan status game saat ini"""
        print(f"\n{'='*80}")
        print(f"📊 STATUS GAME")
        print(f"{'='*80}")
        print(f"Ruangan saat ini: {self.current_room + 1}/{len(self.rooms)}")
        print(f"Nama ruangan: {self.rooms[self.current_room]['name']}")
        print(f"Skor: {self.score}")
        print(f"Ruangan selesai: {len(self.rooms_completed)}/{len(self.rooms)}")
        
        if self.rooms_completed:
            print(f"\nRuangan yang sudah diselesaikan:")
            for room_idx in self.rooms_completed:
                print(f"  ✅ {self.rooms[room_idx]['name']}")
        
        print(f"\nClue yang dikumpulkan: {len(self.collected_clues)}")
    
    def display_ending(self):
        """Tampilkan layar ending"""
        if self.game_state == GameState.ESCAPED:
            print(f"\n{'='*80}")
            print(f"🎉🎉🎉 SELAMAT! ANDA BERHASIL KELUAR! 🎉🎉🎉")
            print(f"{'='*80}")
            print(f"""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║  Anda telah berhasil melarikan diri dari benteng VOC!                    ║
║                                                                           ║
║  Melalui perjalanan ini, Anda telah mempelajari:                        ║
║  - Sejarah penjajahan Belanda di Nusantara                              ║
║  - Tokoh-tokoh penting dalam sejarah Indonesia                          ║
║  - Peristiwa-peristiwa yang membentuk kemerdekaan                       ║
║  - Logika dan pemikiran kritis                                          ║
║                                                                           ║
║  SKOR AKHIR: {self.score} poin                                         ║
║                                                                           ║
║  Semoga pengetahuan ini membuat Anda menghargai kemerdekaan!            ║
║  Merdeka! 🇮🇩                                                            ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
            """)
    
    def quit_game(self):
        """Keluar dari permainan"""
        print("\n👋 Terima kasih telah bermain Escape Room Nusantara!")
        print(f"Skor akhir: {self.score}")
        self.game_state = GameState.GAME_OVER

def main():
    """Entry point"""
    game = EscapeRoomGame()
    game.display_welcome()

if __name__ == "__main__":
    main()
