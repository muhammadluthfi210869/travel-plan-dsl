grammar TravelPlan;

// ========== PARSER RULES ==========

// Root rule
program
    : perjalanan EOF
    ;

// Perjalanan concept
perjalanan
    : 'Perjalanan' ':' tujuan=STRING
      'Mulai' ':' tanggalMulai=STRING
      'Selesai' ':' tanggalSelesai=STRING
      (aktivitas | transportasi | akomodasi)*
    ;

// Aktivitas concept
aktivitas
    : 'Aktivitas' ':' namaKegiatan=STRING
      'WaktuMulai' ':' waktuMulai=TIME
      'Durasi' ':' durasi=NUMBER
    ;

// Transportasi concept
transportasi
    : 'Transportasi' ':' jenisKendaraan=STRING
      'Detail' ':' detail=STRING
      'Berangkat' ':' waktuBerangkat=TIME
      'Tiba' ':' waktuTiba=TIME
    ;

// Akomodasi concept
akomodasi
    : 'Akomodasi' ':' namaHotel=STRING
      'Alamat' ':' alamat=STRING
      'CheckIn' ':' checkIn=TIME
      'CheckOut' ':' checkOut=TIME
    ;

// ========== LEXER RULES ==========

// Keywords (must come before STRING)
PERJALANAN  : 'Perjalanan' ;
MULAI       : 'Mulai' ;
SELESAI     : 'Selesai' ;
AKTIVITAS   : 'Aktivitas' ;
TRANSPORTASI: 'Transportasi' ;
AKOMODASI   : 'Akomodasi' ;
WAKTU_MULAI : 'WaktuMulai' ;
DURASI      : 'Durasi' ;
DETAIL      : 'Detail' ;
BERANGKAT   : 'Berangkat' ;
TIBA        : 'Tiba' ;
ALAMAT      : 'Alamat' ;
CHECKIN     : 'CheckIn' ;
CHECKOUT    : 'CheckOut' ;

// Tokens (order matters! More specific first)
COLON       : ':' ;
TIME        : [0-9][0-9] ':' [0-9][0-9] ;  // Must come before NUMBER
NUMBER      : [0-9]+ ;
STRING      : [a-zA-Z0-9] [a-zA-Z0-9.,\\-_'#@&+/]* (' ' [a-zA-Z0-9] [a-zA-Z0-9.,\\-_'#@&+/]*)* ;  // Supports punctuation and multi-word

// Whitespace and comments
WS          : [ \t\r\n]+ -> skip ;
COMMENT     : '//' ~[\r\n]* -> skip ;
