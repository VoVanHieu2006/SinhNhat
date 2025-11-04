import streamlit as st
import time
from datetime import datetime

# --- CẤU HÌNH TRANG WEB ---
st.set_page_config(
    page_title="🎂 Chúc Mừng Sinh Nhật!",
    page_icon="🎂",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- CSS TÙY CHỈNH ĐỂ TRANG WEB ĐẸP HƠN ---
st.markdown("""
    <style>
    /* Nền gradient đẹp mắt */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        background-attachment: fixed;
    }
    
    /* Thiết kế cho tiêu đề chính */
    .main-title {
        text-align: center;
        color: white;
        font-size: 3.5em;
        font-weight: bold;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.3);
        animation: glow 2s ease-in-out infinite alternate;
        padding: 20px;
        margin-bottom: 30px;
    }
    
    @keyframes glow {
        from { text-shadow: 0 0 10px #fff, 0 0 20px #fff, 0 0 30px #e60073; }
        to { text-shadow: 0 0 20px #fff, 0 0 30px #ff4da6, 0 0 40px #ff4da6; }
    }
    
    /* Hộp nội dung đẹp */
    .content-box {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 30px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.2);
        margin: 20px 0;
    }
    
    /* Hiệu ứng cho ảnh */
    .stImage {
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        transition: transform 0.3s ease;
    }
    
    .stImage:hover {
        transform: scale(1.02);
    }
    
    /* Nút bấm đẹp hơn */
    .stButton > button {
        background: linear-gradient(45deg, #FF6B6B, #FF8E53);
        color: white;
        font-size: 1.5em;
        font-weight: bold;
        padding: 15px 40px;
        border: none;
        border-radius: 50px;
        box-shadow: 0 5px 15px rgba(255,107,107,0.4);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(255,107,107,0.6);
    }
    
    /* Hiệu ứng cho lời chúc */
    .message-card {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        border-radius: 15px;
        padding: 25px;
        margin: 20px 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        border-left: 5px solid #ff6b6b;
    }
    
    /* Animation cho emoji */
    .floating-emoji {
        animation: float 3s ease-in-out infinite;
        display: inline-block;
        font-size: 2em;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-20px); }
    }
    
    /* Countdown timer */
    .countdown {
        text-align: center;
        font-size: 2em;
        color: white;
        font-weight: bold;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        margin: 20px 0;
    }
    
    /* Khung kỷ niệm */
    .memory-box {
        background: white;
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 3px 10px rgba(0,0,0,0.1);
        border-top: 4px solid #667eea;
    }
    </style>
""", unsafe_allow_html=True)

# --- HIỆU ỨNG TUYẾT RƠI (hoặc hoa giấy rơi) ---
st.markdown("""
    <script>
    const createConfetti = () => {
        const confetti = document.createElement('div');
        confetti.style.position = 'fixed';
        confetti.style.width = '10px';
        confetti.style.height = '10px';
        confetti.style.background = ['#ff6b6b', '#feca57', '#48dbfb', '#ff9ff3'][Math.floor(Math.random() * 4)];
        confetti.style.left = Math.random() * window.innerWidth + 'px';
        confetti.style.top = '-10px';
        confetti.style.opacity = '1';
        confetti.style.borderRadius = '50%';
        document.body.appendChild(confetti);
        
        let fall = setInterval(() => {
            confetti.style.top = parseInt(confetti.style.top) + 3 + 'px';
            confetti.style.opacity = parseFloat(confetti.style.opacity) - 0.01;
            
            if (parseInt(confetti.style.top) > window.innerHeight) {
                clearInterval(fall);
                confetti.remove();
            }
        }, 20);
    };
    </script>
""", unsafe_allow_html=True)

# --- TIÊU ĐỀ CHÍNH ---
st.markdown("""
    <div class="main-title">
        🎂 CHÚC MỪNG SINH NHẬT 🎉
        <div style="font-size: 0.5em; margin-top: 10px;">
            <span class="floating-emoji">🎈</span>
            <span class="floating-emoji" style="animation-delay: 0.5s;">🎁</span>
            <span class="floating-emoji" style="animation-delay: 1s;">🎊</span>
        </div>
    </div>
""", unsafe_allow_html=True)

# --- PHẦN GIỚI THIỆU ---
col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.markdown("""
        <div class="content-box" style="text-align: center;">
            <h3 style="color: #667eea;">💝 Một Món Quà Đặc Biệt Dành Cho Bạn 💝</h3>
            <p style="font-size: 1.1em; color: #555;">
                Hôm nay là một ngày thật đặc biệt! Hãy sẵn sàng đón nhận những điều bất ngờ nhé! 🌟
            </p>
        </div>
    """, unsafe_allow_html=True)

# --- NÚT BẤM CHÍNH ---
st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns([1,2,1])
with col2:
    gift_button = st.button("🎁 BẤM ĐỂ NHẬN QUÀ! 🎁", use_container_width=True)

# --- KHI BẤM NÚT ---
if gift_button:
    # Hiệu ứng balloons
    st.balloons()
    
    # Countdown đếm ngược
    st.markdown('<div class="countdown">🎊 Chuẩn bị đón nhận quà nào! 🎊</div>', unsafe_allow_html=True)
    
    countdown_placeholder = st.empty()
    for i in range(3, 0, -1):
        countdown_placeholder.markdown(f'<div class="countdown">{i}...</div>', unsafe_allow_html=True)
        time.sleep(0.8)
    countdown_placeholder.empty()
    
    # Thêm hiệu ứng tuyết rơi
    st.snow()
    
    # --- PHẦN LỜI CHÚC CHÍNH ---
    st.markdown("""
        <div class="content-box">
            <h1 style="text-align: center; color: #ff6b6b;">
                🎉 CHÚC MỪNG SINH NHẬT! 🎉
            </h1>
            <p style="text-align: center; font-size: 1.3em; color: #667eea; font-weight: bold;">
                Chúc bạn tuổi mới tràn đầy niềm vui và hạnh phúc! 🥳
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # --- HIỂN THỊ ẢNH ---
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([0.5, 3, 0.5])
    with col2:
        try:
            st.image(
                "pu.jpg",
                caption="🌟 Người bạn tuyệt vời nhất! 🌟",
                use_container_width=True
            )
        except FileNotFoundError:
            st.error("⚠️ Hãy thêm ảnh 'pu.jpg' vào thư mục để hiển thị!")
    
    # --- LỜI CHÚC CHI TIẾT ---
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
        <div class="message-card">
            <h2 style="color: #ff6b6b; text-align: center;">💌 Lời Nhắn Gửi Đến Bạn 💌</h2>
            <br>
            <p style="font-size: 1.15em; line-height: 1.8; color: #333;">
                <strong>Gửi người bạn thân yêu của tôi,</strong>
                <br><br>
                Một năm nữa lại trôi qua, và hôm nay là ngày đặc biệt nhất - ngày mà thế giới chào đón một con người tuyệt vời như bạn! 🌈
                <br><br>
                Cảm ơn bạn vì đã luôn ở bên tôi trong những lúc vui cũng như lúc buồn. Cảm ơn vì những tiếng cười sảng khoái, 
                những câu chuyện tâm tình đêm khuya, và tất cả những kỷ niệm đẹp đẽ mà chúng ta đã cùng nhau tạo nên. 🌟
                <br><br>
                Chúc bạn tuổi mới:
                <ul style="font-size: 1.1em;">
                    <li>💪 Luôn khỏe mạnh, tràn đầy năng lượng</li>
                    <li>✨ Thành công rực rỡ trong mọi lĩnh vực</li>
                    <li>❤️ Tình yêu thương tràn ngập xung quanh</li>
                    <li>😊 Nụ cười luôn nở trên môi mỗi ngày</li>
                    <li>🎯 Đạt được tất cả những ước mơ đã đề ra</li>
                    <li>🌺 Ngày càng xinh đẹp và tỏa sáng hơn</li>
                </ul>
                <br>
                Hãy luôn là chính mình, vì bạn đã hoàn hảo theo cách của riêng mình rồi! 💖
                <br><br>
                <strong style="font-size: 1.2em; color: #ff6b6b;">
                    HAPPY BIRTHDAY! 🎂🎊🎉
                </strong>
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # --- PHẦN KỶ NIỆM ---
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
        <div class="content-box">
            <h2 style="color: #667eea; text-align: center;">📸 Những Kỷ Niệm Đẹp 📸</h2>
        </div>
    """, unsafe_allow_html=True)
    
    # Bạn có thể thêm nhiều ảnh kỷ niệm ở đây
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div class="memory-box">
                <h4 style="color: #667eea;">🌟 Điều tôi quý nhất ở bạn</h4>
                <p style="color: #555;">
                    Sự chân thành, lòng tốt và nụ cười rạng rỡ của bạn luôn làm cho mọi người xung quanh 
                    cảm thấy ấm áp và hạnh phúc. Đó là món quà quý giá nhất!
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="memory-box">
                <h4 style="color: #ff6b6b;">💭 Kỷ niệm đáng nhớ nhất</h4>
                <p style="color: #555;">
                    Những lần chúng ta cùng nhau trải qua khó khăn (kèm vật lý), cùng nhau chia sẻ niềm vui (bạn mời tôi vào chapter)... 
                    Tất cả đều là những ký ức tuyệt vời mà tôi sẽ luôn trân trọng!
                </p>
            </div>
        """, unsafe_allow_html=True)
    

    # --- KẾT THÚC ---
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
        <div class="content-box" style="text-align: center; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">
            <h3>🎊 Một lần nữa, CHÚC MỪNG SINH NHẬT! 🎊</h3>
            <p style="font-size: 1.1em;">Mong rằng năm tuổi mới sẽ mang đến cho bạn vô vàn điều tuyệt vời! ✨</p>
            <p style="font-size: 2em;">🎂🎈🎁🎉💖</p>
        </div>
    """, unsafe_allow_html=True)

else:
    # --- PHẦN HIỂN THỊ KHI CHƯA BẤM NÚT ---
    st.markdown("<br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.markdown("""
            <div class="content-box" style="text-align: center;">
                <p style="font-size: 3em;">🎁</p>
                <p style="font-size: 1.2em; color: #667eea; font-weight: bold;">
                    Món quà đang chờ bạn ở phía trên! 👆
                </p>
            </div>
        """, unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
    <div style="text-align: center; color: white; font-size: 0.9em; text-shadow: 1px 1px 2px rgba(0,0,0,0.3);">
        Made with ❤️ for an amazing friend | © 2025
    </div>
""", unsafe_allow_html=True)