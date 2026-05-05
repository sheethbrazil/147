# ==========================================================
# TurkixG1 Community Bot - V7.2 (The Ultimate Full Version)
# ==========================================================
import os
import json
import asyncio
import logging
import datetime
from typing import Optional, Dict, Any, List

import discord
from discord.ext import commands, tasks
from discord import app_commands

# ==========================================================
# CONFIG & CHANNELS
# ==========================================================
TOKEN = os.getenv("DISCORD_TOKEN") or "YOUR_BOT_TOKEN_HERE"
GUILD_ID = 1407568064987533473

TICKET_PANEL_CHANNEL_ID = 1468769718029779146
TICKET_CATEGORY_ID = 1468769662841126955
TICKET_LOG_CHANNEL_ID = 1471981262351634474

SERVER_PANEL_CHANNEL_ID = 1471983685703176376
WELCOME_CHANNEL_ID = 1429240464720134288
CHAT_CHANNEL_ID = 1500391983913635952
RULES_CHANNEL_ID = 1429240462014943243
LEVEL_INFO_CHANNEL_ID = 1429240470630043743

SUGGESTION_CHANNEL_ID = 1429240482583678998
SUGGESTION_MIRROR_CHANNEL_ID = 1492312089950294086

# رومات النظام الإداري الجديد
APP_MAIN_PANEL_ROOM = 1491934056982642689
STAFF_APPLY_LOG_CHANNEL_ID = 1490081954656288990
KICK_STAFF_APPLY_LOG_CHANNEL_ID = 1490082219040178178
STAFF_POINTS_ROOM = 1501266826519117946
ADMIN_CONTROL_ROOM = 1501267342598996172
LOGIN_ROOM_ID = 1501268166721015920

ABSENCE_PANEL_CHANNEL_ID = 1494073964950061318
ABSENCE_REQUEST_CHANNEL_ID = 1494074275785871560

# روم البانل السري وروم اللوق
ADMIN_PANEL_CHANNEL_ID = 1499559527979159605
ADMIN_LOG_CHANNEL_ID = 1500189227101454376

STATS_VOICE_CHANNEL_ID = 1429240468616777909
AFK_VOICE_CHANNEL_ID = 1476550088636633234

# ==========================================================
# ROLES
# ==========================================================
GIRL_TICKET_ROLE_ID = 1488192711566561300
SUPPORT_TICKET_ROLE_ID = 1477411291856638044
ADMIN_TICKET_ROLE_ID = 1488194280710344776

TURKI_LIVE_ROLE_ID = 1492301102589280329
AJR_ROLE_ID = 1492300158786994287
HYPESQUAD_EVENTS_ROLE_ID = 1492300452597993552

STAFF_ACCEPT_ROLE_1 = 1477411291856638044
STAFF_ACCEPT_ROLE_2 = 1482227629720342670
ADMIN_PANEL_ROLE_ID = 1477411291856638044
MASTER_ADMIN_ROLE_ID = 1488194280710344776

DEFAULT_ROLE_IDS = [
    1427783336696217791,
    1492300158786994287,
    1492301102589280329,
    1492300452597993552,
]

# ==========================================================
# EMOJIS, IMAGES & LINKS
# ==========================================================
WA_ALAYKUM_EMOJI_ID = 1458212400678440992
BRB_EMOJI_ID = 1472834069384396902
YOUTUBE_EMOJI_ID = 1492304250485735424
KICK_EMOJI_ID = 1488976120140533790
X_EMOJI_ID = 1471977160884355145
INSTAGRAM_EMOJI_ID = 1471977324059689062
SNAPCHAT_EMOJI_ID = 1471977043867467827
WHATSAPP_EMOJI_ID = 1471977202642845726

TICKET_PANEL_IMAGE = "https://i.postimg.cc/44HwB7nw/bf065a3adff926c0.png"
TICKET_INFO_IMAGE = "https://i.postimg.cc/KjDVHkB1/unwatermarked-Gemini-Generated-Image-o91tpfo91tpfo91t.png"
SUCCESS_IMAGE = "https://i.postimg.cc/sfLq2CGn/copyright-success.png"
WAIT_IMAGE = "https://i.postimg.cc/MKVw2p3G/copyright-wait.png"
SERVER_PANEL_IMAGE = "https://i.postimg.cc/KjDVHkB1/unwatermarked-Gemini-Generated-Image-o91tpfo91tpfo91t.png"
ROLES_IMAGE = "https://i.postimg.cc/ZRT6LWYn/unwatermarked-Gemini-Generated-Image-ts7vx0ts7vx0ts7v-(1).png"
ABSENCE_PANEL_IMAGE = "https://i.postimg.cc/htHjLsRc/a.png"

# روابط النظام الإداري الجديد الرمادي
LOGO_URL = "https://i.postimg.cc/KYVyPMD4/unwatermarked-Gemini-Generated-Image-yvq30tyvq30tyvq3.png"
BANNER_URL = "https://i.postimg.cc/KjDVHkB1/unwatermarked-Gemini-Generated-Image-o91tpfo91tpfo91t.png"

YOUTUBE_URL = "https://www.youtube.com/@TurkizG1"
KICK_URL = "https://kick.com/turkixg1"
X_URL = "https://x.com/turkixg1"
INSTAGRAM_URL = "https://www.instagram.com/turkixg1/"
SNAPCHAT_URL = "https://www.snapchat.com/@turkima2024?invite_id=PVlkTG5q&locale=en_AE&share_id=XlDbRSSlQ1aIwmffPgbtwg&sid=c25b11fcd0b3451795624161cbba7e13"
WHATSAPP_URL = "https://whatsapp.com/channel/0029VbBbXRz5fM5bQJk4fR2i"

PURPLE = discord.Color.from_str("#8a8a8a")
GREY = discord.Color.from_str("#8a8a8a")
SUCCESS = discord.Color.green()
ERROR = discord.Color.red()
GOLD = discord.Color.gold()

PANEL_STORE_FILE = "panel_store.json"
TICKET_STORE_FILE = "tickets_store.json"
SUGGESTION_STORE_FILE = "suggestions_store.json"
ABSENCE_STORE_FILE = "absence_store.json"
STAFF_DATA_FILE = "staff_data.json"

logging.basicConfig(level=logging.INFO)

# ==========================================================
# STORAGE
# ==========================================================
def load_json(path: str, default: Any) -> Any:
    if not os.path.exists(path):
        return default
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default

def save_json(path: str, data: Any) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

panel_store = load_json(PANEL_STORE_FILE, {})
tickets_store: Dict[str, Dict[str, Any]] = load_json(TICKET_STORE_FILE, {})
suggestions_store: Dict[str, Dict[str, Any]] = load_json(SUGGESTION_STORE_FILE, {})
absence_store: Dict[str, Dict[str, Any]] = load_json(ABSENCE_STORE_FILE, {})
staff_data: Dict[str, Dict[str, Any]] = load_json(STAFF_DATA_FILE, {})

# ==========================================================
# BOT CLASS SETUP
# ==========================================================
class TurkixBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        intents.members = True
        intents.voice_states = True
        intents.presences = True # <--- التعديل هنا: إضافة صلاحية قراءة حالة الأعضاء
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        self.add_view(TicketMainPanelView())
        self.add_view(ServerPanelView())
        self.add_view(AbsencePanelView())
        self.add_view(AdminPanelView())
        self.add_view(AppDropdownView())
        self.add_view(LoginView())
        self.add_view(StaffPointsView())
        self.add_view(AdminManagePointsView())
        self.add_view(RulesView())
        self.add_view(RolesView())

        for ticket_channel_id in list(tickets_store.keys()):
            self.add_view(TicketControlsView(int(ticket_channel_id)))

        for suggestion_id, data in suggestions_store.items():
            disabled = data.get("status") in ("accepted", "rejected")
            self.add_view(SuggestionView(suggestion_id, disabled=disabled))

        for request_id, data in absence_store.items():
            self.add_view(AbsenceActionView(request_id))
            if data.get("status") == "pending":
                self.add_view(AbsenceApprovalView(request_id, data["user_id"]))

        self.update_stats_channel.start()
        self.maintain_voice_connection.start()
        self.auto_points_task.start()
        self.ticket_timeout_task.start()

    @tasks.loop(minutes=10)
    async def update_stats_channel(self):
        guild = self.get_guild(GUILD_ID)
        if guild:
            channel = guild.get_channel(STATS_VOICE_CHANNEL_ID)
            if channel and isinstance(channel, discord.VoiceChannel):
                new_name = f"👥・Members・{guild.member_count}"
                if channel.name != new_name:
                    try:
                        await channel.edit(name=new_name)
                    except Exception as e:
                        logging.error(f"Failed to update stats channel: {e}")

    @update_stats_channel.before_loop
    async def before_stats(self):
        await self.wait_until_ready()

    @tasks.loop(minutes=2)
    async def maintain_voice_connection(self):
        guild = self.get_guild(GUILD_ID)
        if guild:
            vc_channel = guild.get_channel(AFK_VOICE_CHANNEL_ID)
            if vc_channel and isinstance(vc_channel, discord.VoiceChannel):
                voice_client = guild.voice_client
                if not voice_client or not voice_client.is_connected():
                    try:
                        await vc_channel.connect(self_deaf=True, self_mute=True)
                        logging.info("Joined 24/7 Voice Channel.")
                    except Exception as e:
                        logging.error(f"Failed to join voice: {e}")

    @maintain_voice_connection.before_loop
    async def before_voice(self):
        await self.wait_until_ready()

    @tasks.loop(minutes=30)
    async def auto_points_task(self):
        for uid, data in staff_data.items():
            if data.get('is_logged_in'):
                data['points'] = data.get('points', 0) + 10
        save_json(STAFF_DATA_FILE, staff_data)
        
    @auto_points_task.before_loop
    async def before_pts(self):
        await self.wait_until_ready()

    @tasks.loop(minutes=1)
    async def ticket_timeout_task(self):
        now = datetime.datetime.now().timestamp()
        for channel_id, t_data in list(tickets_store.items()):
            if not t_data.get('has_responded'):
                created_time = t_data.get('created_at', now)
                if (now - created_time) >= 1200:
                    guild = self.get_guild(GUILD_ID)
                    if not guild: continue
                    channel = guild.get_channel(int(channel_id))
                    member = guild.get_member(t_data['owner_id'])
                    if member and channel:
                        try:
                            await member.timeout(discord.utils.utcnow() + datetime.timedelta(days=1), reason="عدم التفاعل في التذكرة لمدة 20 دقيقة")
                        except: pass
                        await channel.send("تم إغلاق التذكرة وإعطاء العضو Timeout بسبب عدم التفاعل.")
                        await asyncio.sleep(2)
                        try: await channel.delete()
                        except: pass
                    tickets_store.pop(channel_id, None)
                    save_json(TICKET_STORE_FILE, tickets_store)

    @ticket_timeout_task.before_loop
    async def before_timeout(self):
        await self.wait_until_ready()

bot = TurkixBot()

# ==========================================================
# HELPERS
# ==========================================================
def mention_channel(channel_id: int) -> str: return f"<#{channel_id}>"
def mention_role(role_id: int) -> str: return f"<@&{role_id}>"
def mention_user(user_id: int) -> str: return f"<@{user_id}>"

def get_guild_emoji(guild: Optional[discord.Guild], emoji_id: int, fallback: str) -> str:
    if guild is None: return fallback
    emoji = guild.get_emoji(emoji_id)
    return str(emoji) if emoji else fallback

def is_ticket_staff(member: discord.Member) -> bool:
    allowed = {GIRL_TICKET_ROLE_ID, SUPPORT_TICKET_ROLE_ID, ADMIN_TICKET_ROLE_ID}
    return member.guild_permissions.administrator or any(r.id in allowed for r in member.roles)

def is_support_staff(member: discord.Member) -> bool:
    return member.guild_permissions.administrator or any(r.id == SUPPORT_TICKET_ROLE_ID for r in member.roles)

def is_admin_panel_staff(member: discord.Member) -> bool:
    return member.guild_permissions.administrator or any(r.id == ADMIN_PANEL_ROLE_ID for r in member.roles)

def permission_denied_embed() -> discord.Embed:
    return discord.Embed(title="Permission Denied", description="You do not have permission to use this action.", color=ERROR)

async def safe_dm(user: discord.abc.User, content: Optional[str] = None, embed: Optional[discord.Embed] = None, view: Optional[discord.ui.View] = None):
    try:
        await user.send(content=content, embed=embed, view=view)
    except Exception:
        pass

def get_main_guild() -> Optional[discord.Guild]:
    return bot.get_guild(GUILD_ID)

async def get_request_channel() -> Optional[discord.TextChannel]:
    guild = get_main_guild()
    if guild is None: return None
    channel = guild.get_channel(ABSENCE_REQUEST_CHANNEL_ID)
    return channel if isinstance(channel, discord.TextChannel) else None

async def get_panel_channel(channel_id: int) -> Optional[discord.TextChannel]:
    guild = get_main_guild()
    if guild is None: return None
    channel = guild.get_channel(channel_id)
    return channel if isinstance(channel, discord.TextChannel) else None

def disable_view(view: discord.ui.View) -> None:
    for child in view.children:
        child.disabled = True

async def log_admin_action(admin: discord.Member, action: str, target: str, reason: str):
    guild = admin.guild
    log_channel = guild.get_channel(ADMIN_LOG_CHANNEL_ID)
    if isinstance(log_channel, discord.TextChannel):
        embed = discord.Embed(title="⚠️ Admin Action Log", color=PURPLE, timestamp=discord.utils.utcnow())
        embed.add_field(name="Admin", value=admin.mention, inline=True)
        embed.add_field(name="Action", value=action, inline=True)
        embed.add_field(name="Target", value=target, inline=False)
        embed.add_field(name="Reason / Msg", value=reason, inline=False)
        embed.set_footer(text=f"Admin ID: {admin.id}")
        await log_channel.send(embed=embed)

async def assign_default_roles_to_member(member: discord.Member) -> None:
    roles_to_add = []
    for role_id in DEFAULT_ROLE_IDS:
        role = member.guild.get_role(role_id)
        if role is not None and role not in member.roles:
            roles_to_add.append(role)
    if roles_to_add:
        try:
            await member.add_roles(*roles_to_add, reason="Auto default roles")
        except Exception:
            pass

async def assign_default_roles_to_all_members() -> None:
    guild = get_main_guild()
    if guild is None: return
    for member in guild.members:
        if member.bot: continue
        await assign_default_roles_to_member(member)

# ==========================================================
# EMBEDS
# ==========================================================
def ticket_panel_embed() -> discord.Embed:
    embed = discord.Embed(
        title="Ticket System",
        description="Welcome to the ticket system, here you can open a ticket and get help from the staff team.\n\n*Please read the rules before opening a ticket.*",
        color=PURPLE,
    )
    embed.set_image(url=TICKET_PANEL_IMAGE)
    return embed

def admin_panel_embed() -> discord.Embed:
    return discord.Embed(
        title="⚙️ Admin Control Panel", 
        description="Use the buttons below to manage the server.\n*Restricted access.*", 
        color=PURPLE
    )

def ticket_info_embed() -> discord.Embed:
    embed = discord.Embed(
        title="Ticket System",
        description="Welcome to the ticket system, here you can open a ticket and get help from the staff team.\n\n*Please read the rules before opening a ticket.*",
        color=PURPLE,
    )
    embed.set_image(url=TICKET_INFO_IMAGE)
    return embed

def ticket_created_success_embed() -> discord.Embed:
    embed = discord.Embed(title="Ticket Created", description="Your ticket has been created successfully.", color=SUCCESS)
    embed.set_image(url=SUCCESS_IMAGE)
    return embed

def ticket_waiting_embed(ticket_type_label: str) -> discord.Embed:
    embed = discord.Embed(
        title=f"Ticket Created - {ticket_type_label}",
        description="Please wait for the staff to assist you, To save time, please write the full reason for opening the ticket.",
        color=PURPLE,
    )
    embed.set_image(url=WAIT_IMAGE)
    return embed

def ticket_reason_embed(reason: str) -> discord.Embed:
    return discord.Embed(title="Ticket System - Reason", description=reason, color=PURPLE)

def ticket_claimed_embed(admin: discord.Member) -> discord.Embed:
    embed = discord.Embed(title="Ticket System", description=f"The ticket has been claimed by {admin.mention}.", color=SUCCESS)
    embed.set_image(url=SUCCESS_IMAGE)
    return embed

def rules_main_embed() -> discord.Embed:
    desc = (
        "# قوانين السيرفر\n"
        "احترام جميع الأعضاء والآراء\n"
        "يمنع النشر بأي شكل من الأشكال ، سواء لسيرفرات أو لقنوات أو حسابات إلخ ، المسموح فقط قنوات تركي وشخص استريمر \n"
        "يمنع السب والتحريض على المشاكل والمظاهرات بكل أنواعها\n"
        "يمنع مضايقه الآخرين حتى لو كان مزاحًا ، نظام خويي و خويي هاد ب خاص حقكم مو هنا\n"
        "يمنع استخدام (البلوقين) منعًا باتا عقوبتها حظرك من السيرفر\n"
        "يمنع نشر التحذيرات التي تم ارسالها من الادارة او نشر محتوى التذاكر الخاصة بالدعم الفني في السيرفر\n"
        "عدم إزعاج الإدارة إلا للضرورة\n"
        "يمنع التطرق للمواضيع الخارجة عن حدود الآداب العامة أو للمواضيع الشاذة وإلخ\n"
        "يمنع طلب الرتب أو التلميح لذلك , الإدارة العليا لها الحرية باختيار وإعطاء الرتب وهم اعلم بمن يستحقها\n"
        "يمنع طلب المال أو أي شيء مماثل له سواء مال في لعبه أو غيرها وإلخ\n"
        "يمنع التطرق للمواضيع السياسية , الدينية , العرقية , العنصرية وإلخ بأي شكل من الأشكال\n"
        "يمنع وضع صورة او اسم مخل بآداب وعادات مجتمعنا\n"
        "يمنع الحرق المسلسلات والأفلام والإنمي والمباريات ما عدا البثوث\n"
        "لكل شات وظيفة مخصصه , يمنع استخدام أي شات بطريقة مخالفة لوظيفته الأساسية\n"
        "يمنع إعطاء حسابك لأشخاص آخرين\n"
        "يمنع البيع والشراء والترويج بجميع أنواعه منعا باتا\n"
        "يمنع السبام بكل أشكاله (تكرار الكلام ، الرسائل ، النقاط)\n"
        "يمنع كتابة كود TG1 بطريقة خاطئة \n"
        "ممنوع تمنشن شونق او استريمرز و يُمنع منشن جميع صناع المحتوى كذلك \n"
        "يمنع تشفير السب و التحدث او جلب سيره الاجندات مثل المثلين والمتحولين والإهانات بأي شكل من الأشكال مثل كلمة عمك ، طفل ...الخ\n"
        "يمنع التدخل بالقرارات الإدارية وتعاند عليهم وتقليل من شائنهم ، فنحن أعلم بما نفعل\n"
        "عدم انتحال شخصية إداري أو ستريمر أو أو اي شخصية في الالعاب فايف ام أو أي رتبة شرفية في السيرفر\n\n"
        "# ملاحظــات\n"
        "يوجد بعض القوانين المخصصة لبعض الرومات الرجاء رويتها ، اضغط على الأزرار التي في أسفل الرسالة\n"
        f"إذا كانت لديك شكوى أو مشكلة توجه إلى {mention_channel(TICKET_PANEL_CHANNEL_ID)} واطلب المساعدة\n"
        "لسنا مسؤولين عن المشكلات الخارجية الآتية من سيرفرات أخرى\n"
        "لسنا مسؤولين عن الأشخاص الذين لم يتطلعوا على القوانين\n"
        "مخالفتك لـ هذه القوانين ستعرضك للعقوبات"
    )
    return discord.Embed(title="قوانين السيرفر", description=desc, color=PURPLE)

def public_chat_rules_embed() -> discord.Embed:
    desc = (
        "الحد المسموح للإيموجيات 15 فقط\n"
        "الحد المسموح للمنشن 10 فقط\n"
        "الحد المسموح بالحرف 350 وبعدها يحذفها البوت\n"
        "الحد المسموح للصور في الرسالة على حسب الحد الطبيعي للديسكورد ويتغير مع تحديثات ديسكورد، حاليا هو 10\n"
        "مواضيع الحب ممنوعة بأي شكل من الأشكال\n"
        "يمنع منشن الإدارة العليا\n"
        "يمنع التحدث بغير اللغة العربية والإنجليزية وعدم التكلم بلغة غير مفهومة يشمل الرسائل والفيديوهات والصور ..إلخ\n"
        "يمنع فتح المواضيع المشكوك فيها سواء (دينية، عرقية إلخ)\n"
        "يمنع تشويه منظر الشات بأي شكل من الأشكال\n"
        "يمنع قول (أهينك) أو مشابه لها\n"
        "ممنوع انتحال شغل الإدارة يعني ممنوع تقول لشخص مثلا المنشن حده يوجد إدارة تنفذ الشغل"
    )
    return discord.Embed(title="قوانين الشات العام", description=desc, color=PURPLE)

def kick_chat_rules_embed() -> discord.Embed:
    desc = (
        "يُمنع تكرار ما تقوله الإدارة\n"
        "يُحظر نشر معلومات غير مؤكدة أو كاذبة، مثل أوقات البث، حيث أن الجهة المسؤولة عن نشر مواقيت البث هي الإدارة فقط\n"
        "يُمنع التحدث في مواضيع لا تخص محتوى البث أو أحمد بشكل عام. أي حديث خارج عن هذا السياق في الشات العام\n"
        "يُحظر الجدال مع الإدارة أو التسبب في مشاكل أو إحداث فوضى في الشات\n"
        "يُمنع الرد على الأعضاء في حال وجود الإدارة في الشات\n"
        "التشكيك في كلام الإدارة أو تكرار الأسئلة أو إزعاج الإداريين غير مسموح\n"
        "يُحظر تقمص أي شخصية من شخصيات قراند بأي شكل من الأشكال\n"
        "يُمنع إستعمال الستيكرات\n"
        "يُمنع الغلط على اي ستريمر او صانع محتوى\n"
        "يُمنع قول كم تبقى على البث ( باقي دقيقه الخ..)\n"
        "يُمنع التوقعات و الاحاسيس بجميع اشكالها في الشات لتجنب الهبد ( اتوقع مافي بث ، احتمال مافي بث )\n"
        "يُمنع السطاوة و الجداول و التهوي"
    )
    return discord.Embed(title="قوانين الشات الكيك", description=desc, color=PURPLE)

def notification_roles_embed() -> discord.Embed:
    embed = discord.Embed(
        title="Notification Roles",
        description="الجميع معتمد بأشياء مختلفة للتأكد من أنك فقط تأخذ رتب ذات صلة بك، ويمكنك اختيار الإشعارات التي ترغب في الاشتراك فيها. ما عليك سوى الضغط على الزر في الأسفل",
        color=PURPLE,
    )
    embed.set_thumbnail(url=ROLES_IMAGE)
    return embed

def social_media_embed() -> discord.Embed:
    embed = discord.Embed(
        title="وسائل التواصل الاجتماعي",
        description="اهلاً وسهلاً بك في قسم وسائل التواصل الاجتماعي الخاصة بتركي، يمكنك الوصول إلى جميع الحسابات الرسمية عن طريق الأزرار الموجودة بالأسفل.",
        color=PURPLE,
    )
    embed.set_thumbnail(url=ROLES_IMAGE)
    return embed

def server_panel_embed() -> discord.Embed:
    embed = discord.Embed(
        description=(
            "شكر لانضمامك في خادم TurkixG1 Community الرسمي\n"
            "يمكنك مشاهدة جميع القوانين والأنظمة، ولا ننسى أيضًا أنه يمكنك أخذ رتبه من رتب الإشعارات عن طريق الأزرار الموجودة ب الأسفل ، وفي حال تريد فهم السيرفر بشكل افضل وأجمل يمكنك الضغط على زر قراءة المعلومات"
        ),
        color=PURPLE,
    )
    embed.set_image(url=SERVER_PANEL_IMAGE)
    return embed

def welcome_embed(member: discord.Member) -> discord.Embed:
    embed = discord.Embed(
        title="👋 Welcome!",
        description=(
            f"Welcome {member.mention} !\n\n"
            f"💬 Say Hi in {mention_channel(CHAT_CHANNEL_ID)}\n"
            f"📜 Check Rules {mention_channel(RULES_CHANNEL_ID)}\n"
            f"🛠️ Support in {mention_channel(TICKET_PANEL_CHANNEL_ID)}\n\n"
            f"Member #{member.guild.member_count}"
        ),
        color=GOLD,
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    return embed

def suggestion_embed(text: str, author: discord.Member, status: str = "pending", upvotes: int = 0, downvotes: int = 0) -> discord.Embed:
    color = PURPLE
    status_text = "⏳ Pending"
    if status == "accepted":
        color = SUCCESS
        status_text = "✅ Accepted"
    elif status == "rejected":
        color = ERROR
        status_text = "❌ Rejected"

    embed = discord.Embed(title="📝 New Suggestion", color=color)
    embed.add_field(name="Suggestion", value=text[:1024], inline=False)
    embed.add_field(name="Status", value=f"{status_text}\n\n👍 Support: {upvotes}\n👎 Reject: {downvotes}", inline=False)
    embed.set_footer(text=f"Suggested by {author} • {discord.utils.utcnow().strftime('%Y-%m-%d %H:%M UTC')}")
    embed.set_thumbnail(url=author.display_avatar.url)
    return embed

def application_embed(title: str, applicant: discord.Member, fields: List[tuple[str, str]]) -> discord.Embed:
    embed = discord.Embed(title=title, description=f"Applicant: {applicant.mention}\nUser ID: `{applicant.id}`", color=PURPLE)
    for name, value in fields:
        embed.add_field(name=name, value=value or "-", inline=False)
    embed.set_thumbnail(url=applicant.display_avatar.url)
    return embed

def absence_panel_embed() -> discord.Embed:
    embed = discord.Embed(color=PURPLE)
    embed.set_image(url=ABSENCE_PANEL_IMAGE)
    return embed

def absence_request_embed(member: discord.Member, reason: str, start_date: str, end_date: str) -> discord.Embed:
    embed = discord.Embed(title="طلب غياب جديد", color=PURPLE)
    embed.add_field(name="الإداري", value=member.mention, inline=False)
    embed.add_field(name="User ID", value=str(member.id), inline=False)
    embed.add_field(name="السبب", value=reason, inline=False)
    embed.add_field(name="البداية", value=start_date, inline=True)
    embed.add_field(name="النهاية", value=end_date, inline=True)
    embed.add_field(name="الحالة", value="قيد المراجعة", inline=False)
    embed.set_thumbnail(url=member.display_avatar.url)
    return embed

def absence_extend_embed(user_mention: str, user_id: int, old_end: str, new_end: str, reason: str) -> discord.Embed:
    embed = discord.Embed(title="طلب تمديد إجازة", color=PURPLE)
    embed.add_field(name="الإداري", value=user_mention, inline=False)
    embed.add_field(name="User ID", value=str(user_id), inline=False)
    embed.add_field(name="النهاية القديمة", value=old_end, inline=True)
    embed.add_field(name="النهاية الجديدة", value=new_end, inline=True)
    embed.add_field(name="السبب", value=reason, inline=False)
    embed.add_field(name="الحالة", value="قيد المراجعة", inline=False)
    return embed

# ==========================================================
# ADMIN PANEL SYSTEM
# ==========================================================
class AdminPanelModals(discord.ui.Modal):
    def __init__(self, action: str):
        super().__init__(title=f"{action} Member")
        self.action = action
        self.user_id = discord.ui.TextInput(label="User ID", placeholder="123456789012345678", required=True)
        self.reason = discord.ui.TextInput(label="Reason", style=discord.TextStyle.paragraph, required=True)
        
        self.add_item(self.user_id)
        if action == "Timeout":
            self.duration = discord.ui.TextInput(label="Duration (Minutes)", placeholder="e.g. 60 for 1 hour", required=True)
            self.add_item(self.duration)
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        guild = interaction.guild
        try:
            target_user = await guild.fetch_member(int(str(self.user_id)))
        except:
            try:
                target_user = await bot.fetch_user(int(str(self.user_id)))
            except:
                return await interaction.followup.send("❌ Cannot find user with this ID.", ephemeral=True)

        reason_str = str(self.reason)
        target_name = f"{target_user.mention} (`{target_user.id}`)"

        try:
            if self.action == "Ban":
                await guild.ban(target_user, reason=f"{interaction.user}: {reason_str}")
                await log_admin_action(interaction.user, "Ban 🟥", target_name, reason_str)
            elif self.action == "Kick":
                if isinstance(target_user, discord.Member):
                    await guild.kick(target_user, reason=f"{interaction.user}: {reason_str}")
                    await log_admin_action(interaction.user, "Kick 🟧", target_name, reason_str)
                else:
                    return await interaction.followup.send("❌ User is not in the server.", ephemeral=True)
            elif self.action == "Timeout":
                if isinstance(target_user, discord.Member):
                    mins = int(str(self.duration))
                    await target_user.timeout(discord.utils.utcnow() + datetime.timedelta(minutes=mins), reason=f"{interaction.user}: {reason_str}")
                    await log_admin_action(interaction.user, f"Timeout 🟨 ({mins}m)", target_name, reason_str)
                else:
                    return await interaction.followup.send("❌ User is not in the server.", ephemeral=True)
            elif self.action == "Remove Timeout":
                if isinstance(target_user, discord.Member):
                    await target_user.timeout(None, reason=f"{interaction.user}: {reason_str}")
                    await log_admin_action(interaction.user, "Remove Timeout 🟩", target_name, reason_str)
                else:
                    return await interaction.followup.send("❌ User is not in the server.", ephemeral=True)
            
            await interaction.followup.send(f"✅ Successfully executed **{self.action}**.", ephemeral=True)
        except Exception as e:
            await interaction.followup.send(f"❌ Failed: Missing permissions or user is higher role. Error: {e}", ephemeral=True)

class SayMessageModal(discord.ui.Modal, title="Send Message"):
    def __init__(self):
        super().__init__()
        self.channel_id = discord.ui.TextInput(
            label="Channel ID (آيدي الروم)", 
            placeholder="مثال: 1471529008100282519", 
            required=True
        )
        self.message = discord.ui.TextInput(
            label="Message (الرسالة)", 
            style=discord.TextStyle.paragraph, 
            required=True, 
            max_length=2000
        )
        self.add_item(self.channel_id)
        self.add_item(self.message)

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        try:
            target_channel = interaction.guild.get_channel(int(str(self.channel_id).strip()))
            if not target_channel:
                return await interaction.followup.send("❌ الروم غير موجود، تأكد من الآيدي.", ephemeral=True)
        except ValueError:
            return await interaction.followup.send("❌ آيدي الروم غير صالح. الرجاء إدخال أرقام فقط.", ephemeral=True)

        try:
            await target_channel.send(str(self.message))
            await log_admin_action(interaction.user, "Say 💬", target_channel.mention, str(self.message))
            await interaction.followup.send(f"✅ تم إرسال الرسالة بنجاح إلى {target_channel.mention}.", ephemeral=True)
        except Exception as e:
            await interaction.followup.send(f"❌ فشل الإرسال (تأكد من صلاحيات البوت في هذا الروم): {e}", ephemeral=True)

class BroadcastModal(discord.ui.Modal, title="Broadcast Message"):
    message = discord.ui.TextInput(
        label="Message (use (user) to mention)", 
        style=discord.TextStyle.paragraph, 
        required=True, 
        placeholder="Hello (user), we have a new event!"
    )

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.send_message("⏳ Broadcast started... I will send a report to the logs channel when done.", ephemeral=True)
        bot.loop.create_task(self.run_broadcast(interaction, str(self.message)))

    async def run_broadcast(self, interaction: discord.Interaction, text: str):
        success = 0
        failed = 0
        for member in interaction.guild.members:
            if member.bot: continue
            msg = text.replace("(user)", member.mention)
            try:
                await member.send(msg)
                success += 1
            except:
                failed += 1
            await asyncio.sleep(1.5)
        
        report = f"✅ Success: {success} members\n❌ Failed (DMs closed): {failed} members\n\n**Original Message:**\n{text}"
        await log_admin_action(interaction.user, "Broadcast 📢", "All Members", report)

class AdminPanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        
        btn_ban = discord.ui.Button(label="Ban", style=discord.ButtonStyle.danger, emoji="🟥", custom_id="admin_ban")
        btn_ban.callback = self.do_ban
        self.add_item(btn_ban)

        btn_kick = discord.ui.Button(label="Kick", style=discord.ButtonStyle.danger, emoji="🟧", custom_id="admin_kick")
        btn_kick.callback = self.do_kick
        self.add_item(btn_kick)

        btn_timeout = discord.ui.Button(label="Timeout", style=discord.ButtonStyle.secondary, emoji="🟨", custom_id="admin_timeout")
        btn_timeout.callback = self.do_timeout
        self.add_item(btn_timeout)

        btn_rm_timeout = discord.ui.Button(label="Remove Timeout", style=discord.ButtonStyle.success, emoji="🟩", custom_id="admin_rm_timeout")
        btn_rm_timeout.callback = self.do_rm_timeout
        self.add_item(btn_rm_timeout)

        btn_say = discord.ui.Button(label="Say", style=discord.ButtonStyle.primary, emoji="💬", custom_id="admin_say")
        btn_say.callback = self.do_say
        self.add_item(btn_say)

        btn_broadcast = discord.ui.Button(label="Broadcast", style=discord.ButtonStyle.primary, emoji="📢", custom_id="admin_broadcast")
        btn_broadcast.callback = self.do_broadcast
        self.add_item(btn_broadcast)

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if not is_admin_panel_staff(interaction.user):
            await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
            return False
        return True

    async def do_ban(self, interaction: discord.Interaction):
        await interaction.response.send_modal(AdminPanelModals("Ban"))

    async def do_kick(self, interaction: discord.Interaction):
        await interaction.response.send_modal(AdminPanelModals("Kick"))

    async def do_timeout(self, interaction: discord.Interaction):
        await interaction.response.send_modal(AdminPanelModals("Timeout"))

    async def do_rm_timeout(self, interaction: discord.Interaction):
        await interaction.response.send_modal(AdminPanelModals("Remove Timeout"))

    async def do_say(self, interaction: discord.Interaction):
        await interaction.response.send_modal(SayMessageModal())

    async def do_broadcast(self, interaction: discord.Interaction):
        await interaction.response.send_modal(BroadcastModal())


# ==========================================================
# STAFF APPLICATION SYSTEM (English + Grey)
# ==========================================================
class AppRejectReasonModal(discord.ui.Modal, title="Reject Reason"):
    def __init__(self, applicant_id: int, kind: str, message: discord.Message, view: discord.ui.View):
        super().__init__()
        self.applicant_id = applicant_id
        self.kind = kind
        self.target_message = message
        self.target_view = view
        self.reason = discord.ui.TextInput(label="Reason", style=discord.TextStyle.paragraph, required=True)
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        applicant = interaction.guild.get_member(self.applicant_id)
        reason_text = str(self.reason)
        
        if applicant:
            dm_embed = discord.Embed(title=f"Notice of your {self.kind} Application", description="نعتذر تم رفضك من الفريق.", color=GREY)
            dm_embed.add_field(name="📝 | Reason For Rejected:", value=reason_text)
            dm_embed.set_author(name="Turki System", icon_url=LOGO_URL)
            dm_embed.set_image(url=BANNER_URL)
            await safe_dm(applicant, embed=dm_embed)
        
        embed = self.target_message.embeds[0]
        embed.color = ERROR
        embed.add_field(name="Status", value=f"Rejected by {interaction.user.mention}\nReason: {reason_text}", inline=False)
        disable_view(self.target_view)
        await self.target_message.edit(embed=embed, view=self.target_view)
        await interaction.response.send_message("✅ Application rejected with reason.", ephemeral=True)

class ApplicationDecisionSelect(discord.ui.Select):
    def __init__(self, applicant_id: int, kind: str):
        self.applicant_id = applicant_id
        self.kind = kind
        opts = [
            discord.SelectOption(label="Accept", emoji="✅", value="accept"),
            discord.SelectOption(label="Reject", emoji="❌", value="reject"),
            discord.SelectOption(label="Reject with Reason", emoji="📝", value="reject_reason"),
        ]
        super().__init__(placeholder="Choose An Action", min_values=1, max_values=1, options=opts, custom_id=f"app_sel_{applicant_id}_{kind[:4]}")

    async def callback(self, interaction: discord.Interaction):
        if not is_support_staff(interaction.user): return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        action = self.values[0]
        applicant = interaction.guild.get_member(self.applicant_id)
        embed = interaction.message.embeds[0]

        if action == "accept":
            if applicant:
                try:
                    r1 = interaction.guild.get_role(STAFF_ACCEPT_ROLE_1)
                    r2 = interaction.guild.get_role(STAFF_ACCEPT_ROLE_2)
                    roles = [r for r in [r1, r2] if r]
                    if roles: await applicant.add_roles(*roles, reason="App accepted")
                except: pass
                dm_embed = discord.Embed(description=f"تم قبولك في فريق:\n• {self.kind}", color=GREY)
                dm_embed.set_author(name="Turki System", icon_url=LOGO_URL)
                dm_embed.set_image(url=BANNER_URL)
                await safe_dm(applicant, embed=dm_embed)
            embed.color = SUCCESS
            embed.add_field(name="Status", value=f"Accepted by {interaction.user.mention}", inline=False)
            disable_view(self.view)
            await interaction.response.edit_message(embed=embed, view=self.view)

        elif action == "reject":
            if applicant:
                dm_embed = discord.Embed(description=f"نعتذر تم رفضك من:\n• {self.kind}", color=GREY)
                dm_embed.set_author(name="Turki System", icon_url=LOGO_URL)
                dm_embed.set_image(url=BANNER_URL)
                await safe_dm(applicant, embed=dm_embed)
            embed.color = ERROR
            embed.add_field(name="Status", value=f"Rejected by {interaction.user.mention}", inline=False)
            disable_view(self.view)
            await interaction.response.edit_message(embed=embed, view=self.view)

        elif action == "reject_reason":
            await interaction.response.send_modal(AppRejectReasonModal(self.applicant_id, self.kind, interaction.message, self.view))

class StaffDecisionView(discord.ui.View):
    def __init__(self, applicant_id: int, kind: str):
        super().__init__(timeout=None)
        self.add_item(ApplicationDecisionSelect(applicant_id, kind))

class EnglishAppModal(discord.ui.Modal):
    def __init__(self, title: str):
        super().__init__(title=title)
        self.app_title = title
        self.add_item(discord.ui.TextInput(label="Real Name"))
        self.add_item(discord.ui.TextInput(label="Age"))
        self.add_item(discord.ui.TextInput(label="Previous Experience" if "Discord" in title else "Experience in Moderation", style=discord.TextStyle.paragraph))
        if "Discord" in title:
            self.add_item(discord.ui.TextInput(label="Daily Activity (Hours)"))

    async def on_submit(self, interaction: discord.Interaction):
        ch_id = STAFF_APPLY_LOG_CHANNEL_ID if "Discord" in self.app_title else KICK_STAFF_APPLY_LOG_CHANNEL_ID
        channel = interaction.guild.get_channel(ch_id)
        if channel:
            embed = discord.Embed(title=f"📥 | New {self.app_title} | Number: [ {interaction.user.id} ]", color=GREY)
            embed.description = f"• Member Account: ( {interaction.user.mention} )\n• Member Username: ( `{interaction.user.name}` )"
            for child in self.children: embed.add_field(name=child.label, value=str(child), inline=False)
            embed.set_author(name="Turki System", icon_url=LOGO_URL)
            embed.set_image(url=BANNER_URL)
            await channel.send(embed=embed, view=StaffDecisionView(interaction.user.id, self.app_title))
        await interaction.response.send_message("Your application has been submitted successfully.", ephemeral=True)

class AppDropdown(discord.ui.Select):
    def __init__(self):
        opts = [
            discord.SelectOption(label="Discord Staff Application", emoji="🛡️"),
            discord.SelectOption(label="Kick Staff Application", emoji="🎥")
        ]
        super().__init__(placeholder="Apply Here...", min_values=1, max_values=1, options=opts, custom_id="app_dropdown_main_static")

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_modal(EnglishAppModal(title=self.values[0]))

class AppDropdownView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(AppDropdown())

# ==========================================================
# STAFF LOGIN & POINTS
# ==========================================================
class LoginView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Login", style=discord.ButtonStyle.green, custom_id="login_btn")
    async def login(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.status == discord.Status.offline:
            return await interaction.response.send_message("• You must be Online to Login", ephemeral=True)
        uid = str(interaction.user.id)
        if uid not in staff_data: staff_data[uid] = {'points': 0, 'tickets': 0, 'total_time': 0, 'is_logged_in': False}
        staff_data[uid]['is_logged_in'] = True
        staff_data[uid]['login_time'] = datetime.datetime.now().timestamp()
        save_json(STAFF_DATA_FILE, staff_data)

        log_ch = interaction.guild.get_channel(ADMIN_LOG_CHANNEL_ID)
        if log_ch:
            em = discord.Embed(title="🔔 Login", description=f"• Member: {interaction.user.mention}\n• Successfully Logged in.", color=GREY)
            await log_ch.send(embed=em)
        await interaction.response.send_message("You are Logged in Successfully", ephemeral=True)

    @discord.ui.button(label="Logout", style=discord.ButtonStyle.red, custom_id="logout_btn")
    async def logout(self, interaction: discord.Interaction, button: discord.ui.Button):
        uid = str(interaction.user.id)
        if uid in staff_data and staff_data[uid].get('is_logged_in'):
            login_time = staff_data[uid].get('login_time', datetime.datetime.now().timestamp())
            session_sec = datetime.datetime.now().timestamp() - login_time
            staff_data[uid]['total_time'] += session_sec
            staff_data[uid]['is_logged_in'] = False
            save_json(STAFF_DATA_FILE, staff_data)
            
            log_ch = interaction.guild.get_channel(ADMIN_LOG_CHANNEL_ID)
            if log_ch:
                em = discord.Embed(title="🔔 Logout", description=f"• Member: {interaction.user.mention}\n• Time: {int(session_sec//3600)}h - {int((session_sec%3600)//60)}m", color=GREY)
                await log_ch.send(embed=em)
            await interaction.response.send_message("You have been successfully Logged out", ephemeral=True)
        else:
            await interaction.response.send_message("You are not logged in.", ephemeral=True)

class StaffPointsView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="My Points", style=discord.ButtonStyle.blurple, emoji="👤", custom_id="my_pts_btn")
    async def my_points(self, interaction: discord.Interaction, button: discord.ui.Button):
        data = staff_data.get(str(interaction.user.id), {})
        pts = data.get('points', 0)
        tkts = data.get('tickets', 0)
        await interaction.response.send_message(f"Your Points: **{pts}**\nTickets Claimed: **{tkts}**", ephemeral=True)

    @discord.ui.button(label="Top Points", style=discord.ButtonStyle.gray, emoji="🏆", custom_id="top_pts_btn")
    async def top_points(self, interaction: discord.Interaction, button: discord.ui.Button):
        sorted_staff = sorted(staff_data.items(), key=lambda x: x[1].get('points', 0), reverse=True)[:10]
        desc = "\n".join([f"<@{uid}> : {d.get('points', 0)} Points" for uid, d in sorted_staff]) or "No data."
        embed = discord.Embed(title="🏆 Top 10 Staff Points", description=desc, color=GREY).set_image(url=BANNER_URL)
        await interaction.response.send_message(embed=embed, ephemeral=True)

class AdminManagePointsView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if MASTER_ADMIN_ROLE_ID not in [r.id for r in interaction.user.roles] and interaction.user.id != interaction.guild.owner_id:
            await interaction.response.send_message("You do not have permission to use this button.", ephemeral=True)
            return False
        return True

    @discord.ui.button(label="Spend / Manage Points", style=discord.ButtonStyle.green, emoji="💰", custom_id="manage_pts_btn")
    async def manage_pts(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Please use Slash commands to manipulate points for now.", ephemeral=True)

    @discord.ui.button(label="Remove Points", style=discord.ButtonStyle.danger, emoji="➖", custom_id="rm_pts_btn")
    async def rem_pts(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Feature Template - Ready for Modal binding.", ephemeral=True)


# ==========================================================
# TICKETS SYSTEM
# ==========================================================
class TicketMainPanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        btn1 = discord.ui.Button(label="Open Ticket", style=discord.ButtonStyle.success, custom_id="open_ticket_button")
        btn1.callback = self.open_ticket
        self.add_item(btn1)
        btn2 = discord.ui.Button(label="Some Information", style=discord.ButtonStyle.secondary, custom_id="main_some_information")
        btn2.callback = lambda i: i.response.send_message(embed=ticket_info_embed(), ephemeral=True)
        self.add_item(btn2)

    async def open_ticket(self, interaction: discord.Interaction):
        class TypeSelect(discord.ui.Select):
            def __init__(self):
                opts = [
                    discord.SelectOption(label="Administrator Ticket", description="Open a ticket to speak to an administrator.", value="administrator"),
                    discord.SelectOption(label="Support Ticket", description="Open a ticket for support.", value="support"),
                    discord.SelectOption(label="Girl Ticket", description="Open a support ticket for girls only.", value="girl"),
                ]
                super().__init__(placeholder="Please select a type to open a ticket.", min_values=1, max_values=1, options=opts, custom_id="ticket_type_select")
            async def callback(self, inter: discord.Interaction):
                await inter.response.send_modal(TicketReasonModal(self.values[0]))
        
        view = discord.ui.View(timeout=300)
        view.add_item(TypeSelect())
        btn = discord.ui.Button(label="Some Information", style=discord.ButtonStyle.secondary, custom_id="ephemeral_some_info")
        btn.callback = lambda i: i.response.send_message(embed=ticket_info_embed(), ephemeral=True)
        view.add_item(btn)
        await interaction.response.send_message(embed=ticket_info_embed(), view=view, ephemeral=True)

class TicketReasonModal(discord.ui.Modal, title="Ticket System"):
    def __init__(self, ticket_type: str):
        super().__init__()
        self.ticket_type = ticket_type
        self.reason = discord.ui.TextInput(label="Reason", style=discord.TextStyle.paragraph, required=True, max_length=1000)
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        guild = interaction.guild
        cat = guild.get_channel(TICKET_CATEGORY_ID)
        role_id = {"administrator": ADMIN_TICKET_ROLE_ID, "support": SUPPORT_TICKET_ROLE_ID, "girl": GIRL_TICKET_ROLE_ID}[self.ticket_type]
        type_label = {"administrator": "Administrator Ticket", "support": "Support Ticket", "girl": "Girl Ticket"}[self.ticket_type]
        
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True, attach_files=True, embed_links=True),
            guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, manage_channels=True, manage_messages=True, read_message_history=True, attach_files=True),
        }
        target_role = guild.get_role(role_id)
        if target_role: overwrites[target_role] = discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True, manage_messages=True)

        channel_name = f"{self.ticket_type}-{interaction.user.name.lower().replace(' ', '-')}"[:95]
        channel = await guild.create_text_channel(name=channel_name, category=cat, overwrites=overwrites)
        
        tickets_store[str(channel.id)] = {"owner_id": interaction.user.id, "claimed_by": None, "ticket_type": self.ticket_type, "ticket_type_label": type_label, "role_id": role_id, "reason": str(self.reason), "created_at": datetime.datetime.now().timestamp(), "has_responded": False}
        save_json(TICKET_STORE_FILE, tickets_store)

        await channel.send(f"{interaction.user.mention} │ <@&{role_id}>", embeds=[ticket_waiting_embed(type_label), ticket_reason_embed(str(self.reason))], view=TicketControlsView(channel.id))
        
        view = discord.ui.View()
        view.add_item(discord.ui.Button(label="Go to Ticket", style=discord.ButtonStyle.link, url=channel.jump_url))
        await interaction.response.send_message(embed=ticket_created_success_embed(), view=view, ephemeral=True)

class TicketCloseModal(discord.ui.Modal, title="Close Ticket"):
    def __init__(self, channel_id: int):
        super().__init__()
        self.channel_id = channel_id
        self.reason = discord.ui.TextInput(label="Reason (optional)", style=discord.TextStyle.paragraph, required=False, max_length=300)
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        data = tickets_store.get(str(self.channel_id))
        if data:
            log_channel = interaction.guild.get_channel(TICKET_LOG_CHANNEL_ID)
            if log_channel:
                await log_channel.send(f"العضو: {mention_user(data['owner_id'])}\nالاداري: {interaction.user.mention}\nالنوع: {data.get('ticket_type_label', 'Unknown')}")
        await interaction.response.send_message("Closing ticket...", ephemeral=True)
        await asyncio.sleep(2)
        try: await interaction.channel.delete()
        except: pass
        tickets_store.pop(str(self.channel_id), None)
        save_json(TICKET_STORE_FILE, tickets_store)

class TicketControlsView(discord.ui.View):
    def __init__(self, channel_id: int):
        super().__init__(timeout=None)
        self.channel_id = channel_id
        
        c_btn = discord.ui.Button(label="Close", style=discord.ButtonStyle.danger, custom_id=f"ticket_close_{channel_id}")
        c_btn.callback = self.close
        self.add_item(c_btn)
        
        cl_btn = discord.ui.Button(label="Claim", style=discord.ButtonStyle.success, custom_id=f"ticket_claim_{channel_id}")
        cl_btn.callback = self.claim
        self.add_item(cl_btn)
        
        opt_btn = discord.ui.Button(label="Options", style=discord.ButtonStyle.secondary, custom_id=f"ticket_options_{channel_id}")
        opt_btn.callback = lambda i: i.response.send_message("No extra options configured yet.", ephemeral=True)
        self.add_item(opt_btn)

    async def close(self, interaction: discord.Interaction):
        if not is_ticket_staff(interaction.user): return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        await interaction.response.send_modal(TicketCloseModal(self.channel_id))

    async def claim(self, interaction: discord.Interaction):
        if not is_ticket_staff(interaction.user): return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        data = tickets_store.get(str(self.channel_id))
        if data and not data.get("claimed_by"):
            data["claimed_by"] = interaction.user.id
            tickets_store[str(self.channel_id)] = data
            save_json(TICKET_STORE_FILE, tickets_store)
            
            uid = str(interaction.user.id)
            if uid not in staff_data: staff_data[uid] = {'points': 0, 'tickets': 0, 'total_time': 0, 'is_logged_in': False}
            staff_data[uid]['points'] += 5
            staff_data[uid]['tickets'] += 1
            save_json(STAFF_DATA_FILE, staff_data)

            for child in self.children:
                if child.label == "Claim": child.disabled = True
            await interaction.response.edit_message(view=self)
            await interaction.followup.send(embed=ticket_claimed_embed(interaction.user))
        else:
            await interaction.response.send_message("Already claimed.", ephemeral=True)

# ==========================================================
# RULES & ROLES & SOCIALS
# ==========================================================
class RulesButton(discord.ui.Button):
    def __init__(self, label_text: str, style: discord.ButtonStyle, custom_id: str):
        super().__init__(label=label_text, style=style, custom_id=custom_id)
    async def callback(self, interaction: discord.Interaction):
        if self.custom_id == "rules_public":
            await interaction.response.edit_message(embed=public_chat_rules_embed(), view=RulesView())
        elif self.custom_id == "rules_kick":
            await interaction.response.edit_message(embed=kick_chat_rules_embed(), view=RulesView())
        elif self.custom_id == "rules_back":
            await interaction.response.edit_message(embed=rules_main_embed(), view=RulesView())

class RulesView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None) # التعديل اللي يحل مشكلة الـ persistent view
        self.add_item(RulesButton("Public Chat Rules", discord.ButtonStyle.primary, "rules_public"))
        self.add_item(RulesButton("Kick Chat Rules", discord.ButtonStyle.primary, "rules_kick"))
        self.add_item(discord.ui.Button(label="Discord Terms of Service", style=discord.ButtonStyle.link, url="https://discord.com/terms"))
        self.add_item(discord.ui.Button(label="Discord Community Guidelines", style=discord.ButtonStyle.link, url="https://discord.com/guidelines"))
        self.add_item(RulesButton("Back", discord.ButtonStyle.danger, "rules_back"))

class RoleToggleButton(discord.ui.Button):
    def __init__(self, label: str, role_id: int):
        super().__init__(label=label, style=discord.ButtonStyle.secondary, custom_id=f"toggle_role_{role_id}")
        self.role_id = role_id
    async def callback(self, interaction: discord.Interaction):
        role = interaction.guild.get_role(self.role_id)
        if not role: return await interaction.response.send_message("Role not found.", ephemeral=True)
        try:
            if role in interaction.user.roles:
                await interaction.user.remove_roles(role)
                await interaction.response.send_message(f"Removed role: {role.mention}", ephemeral=True)
            else:
                await interaction.user.add_roles(role)
                await interaction.response.send_message(f"Added role: {role.mention}", ephemeral=True)
        except Exception as e: await interaction.response.send_message(f"Error: {e}", ephemeral=True)

class AddAllRolesButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Get All Roles", style=discord.ButtonStyle.primary, custom_id="roles_add_all")
    async def callback(self, interaction: discord.Interaction):
        role_ids = [TURKI_LIVE_ROLE_ID, AJR_ROLE_ID, HYPESQUAD_EVENTS_ROLE_ID]
        roles = [interaction.guild.get_role(rid) for rid in role_ids]
        roles = [r for r in roles if r]
        try:
            await interaction.user.add_roles(*roles)
            await interaction.response.send_message("All notification roles added.", ephemeral=True)
        except Exception as e: await interaction.response.send_message(f"Error: {e}", ephemeral=True)

class RemoveAllRolesButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Remove All Roles", style=discord.ButtonStyle.danger, custom_id="roles_remove_all")
    async def callback(self, interaction: discord.Interaction):
        role_ids = [TURKI_LIVE_ROLE_ID, AJR_ROLE_ID, HYPESQUAD_EVENTS_ROLE_ID]
        roles = [interaction.guild.get_role(rid) for rid in role_ids]
        roles = [r for r in roles if r]
        try:
            await interaction.user.remove_roles(*roles)
            await interaction.response.send_message("All notification roles removed.", ephemeral=True)
        except Exception as e: await interaction.response.send_message(f"Error: {e}", ephemeral=True)

class RolesView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None) # التعديل اللي يحل مشكلة الـ persistent view
        self.add_item(RoleToggleButton("Turki Live", TURKI_LIVE_ROLE_ID))
        self.add_item(RoleToggleButton("Hypesquad Events", HYPESQUAD_EVENTS_ROLE_ID))
        self.add_item(RoleToggleButton("Ajr", AJR_ROLE_ID))
        self.add_item(AddAllRolesButton())
        self.add_item(RemoveAllRolesButton())

class SocialMediaView(discord.ui.View):
    def __init__(self, guild: discord.Guild):
        super().__init__(timeout=300)
        self.add_item(discord.ui.Button(label="YouTube", style=discord.ButtonStyle.link, url=YOUTUBE_URL, emoji=get_guild_emoji(guild, YOUTUBE_EMOJI_ID, "▶️")))
        self.add_item(discord.ui.Button(label="Kick", style=discord.ButtonStyle.link, url=KICK_URL, emoji=get_guild_emoji(guild, KICK_EMOJI_ID, "🟢")))
        self.add_item(discord.ui.Button(label="X", style=discord.ButtonStyle.link, url=X_URL, emoji=get_guild_emoji(guild, X_EMOJI_ID, "🐦")))
        self.add_item(discord.ui.Button(label="Instagram", style=discord.ButtonStyle.link, url=INSTAGRAM_URL, emoji=get_guild_emoji(guild, INSTAGRAM_EMOJI_ID, "📸")))
        self.add_item(discord.ui.Button(label="SnapChat", style=discord.ButtonStyle.link, url=SNAPCHAT_URL, emoji=get_guild_emoji(guild, SNAPCHAT_EMOJI_ID, "👻")))
        self.add_item(discord.ui.Button(label="WhatsApp", style=discord.ButtonStyle.link, url=WHATSAPP_URL, emoji=get_guild_emoji(guild, WHATSAPP_EMOJI_ID, "💬")))


# ==========================================================
# SERVER PANEL SYSTEM
# ==========================================================
class ServerPanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        btn1 = discord.ui.Button(label="Server Rules", style=discord.ButtonStyle.primary, emoji="📜", row=0, custom_id="server_rules_btn")
        btn1.callback = lambda i: i.response.send_message(embed=rules_main_embed(), view=RulesView(), ephemeral=True)
        self.add_item(btn1)
        
        btn2 = discord.ui.Button(label="Read Information", style=discord.ButtonStyle.secondary, emoji="🗺️", row=0, custom_id="read_info_btn")
        btn2.callback = self.read_info
        self.add_item(btn2)
        
        btn3 = discord.ui.Button(label="Roles", style=discord.ButtonStyle.secondary, emoji="⭐", row=0, custom_id="roles_open_btn")
        btn3.callback = lambda i: i.response.send_message(embed=notification_roles_embed(), view=RolesView(), ephemeral=True)
        self.add_item(btn3)
        
        btn4 = discord.ui.Button(label="Social Media", style=discord.ButtonStyle.success, emoji="🌐", row=1, custom_id="social_media_btn")
        btn4.callback = lambda i: i.response.send_message(embed=social_media_embed(), view=SocialMediaView(i.guild), ephemeral=True)
        self.add_item(btn4)
        
        btn5 = discord.ui.Button(label="New?", style=discord.ButtonStyle.secondary, emoji="🍀", row=1, custom_id="new_btn")
        btn5.callback = self.new_member_info
        self.add_item(btn5)
        
        btn6 = discord.ui.Button(label="Apply", style=discord.ButtonStyle.link, emoji="📝", row=1, url=f"https://discord.com/channels/{GUILD_ID}/{APP_MAIN_PANEL_ROOM}")
        self.add_item(btn6)

    async def read_info(self, interaction: discord.Interaction):
        text = (
            "كبداية لك في سيرفر تحتاج تتعرف على أقسام السيرفر والأنظمة والقوانين الموجودة ، TurkixG1 حياك الله في سيرفر تركي\n"
            "لمعرفة القوانين السيرفر وشرح الأقسام والرولات ونبذة عن سيرفر\n"
            "الرجاء الضغط على الزر Read Information\n\n"
            "لمعرفة النظام التفاعل الموجود في السيرفر والمميزات الخاصة بها\n"
            "تقدر عن طريق النظام التفاعل أخذ رولات تكسب فيها بعض المميزات مثل : إرسال الصور ، إرسال الايموجيات ، إرسال الصور ، للمزيد من المعلومات\n"
            f"تفضل اذهب إلى الروم {mention_channel(LEVEL_INFO_CHANNEL_ID)}\n\n"
            "لديك مشكلة ، استفسار ، تقديم شكوى على شخص ، فتح كلان\n"
            f"تفضل اذهب إلى الروم {mention_channel(TICKET_PANEL_CHANNEL_ID)} ، سوف يكون معك فريق الإدارة بالتذكرة المدرب باحترافية والإجابة عن أسئلتكم بدقة \n\n"
            "هكذا أنت على علم بالملاحظات المهمة والتي سوف تساعدك على خوض تجربة ورحلة ممتعة في السيرفر ، رحلة سعيدة يا أسطورة"
        )
        await interaction.response.send_message(text, ephemeral=True)

    async def new_member_info(self, interaction: discord.Interaction):
        content = (
            "كبداية لك في السيرفر تحتاج تتعرف على أقسام السيرفر والأنظمة والقوانين الموجودة، حياك الله في سيرفر تركي\n\n"
            "لمعرفة قوانين السيرفر وشرح الأقسام والرولات ونبذة عن السيرفر\n"
            "الرجاء الضغط على زر Read Information\n\n"
            "لمعرفة نظام التفاعل الموجود في السيرفر والمميزات الخاصة به\n"
            "تقدر من خلال نظام التفاعل أخذ رولات تكسب فيها بعض المميزات مثل: إرسال الصور، الإيموجيات وغيرها\n"
            f"للمزيد من المعلومات توجه إلى الروم:\n{mention_channel(LEVEL_INFO_CHANNEL_ID)}\n\n"
            "لديك مشكلة، استفسار، تقديم شكوى على شخص، أو فتح كلان\n"
            f"تفضل اذهب إلى الروم:\n{mention_channel(TICKET_PANEL_CHANNEL_ID)}\n"
            "وسيكون معك فريق الإدارة بالتذكرة للرد عليك بكل احترافية\n\n"
            "هكذا تكون على علم بالملاحظات المهمة والتي ستساعدك على خوض تجربة ممتعة في السيرفر\n"
            "رحلة سعيدة يا أسطورة 🌟"
        )
        await interaction.response.send_message(content, ephemeral=True)


# ==========================================================
# ABSENCE SYSTEM
# ==========================================================
class AbsencePanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        btn = discord.ui.Button(label="طلب غياب", style=discord.ButtonStyle.primary, emoji="📝", custom_id="absence_request_open")
        btn.callback = lambda i: i.response.send_modal(AbsenceRequestModal())
        self.add_item(btn)

class AbsenceRequestModal(discord.ui.Modal, title="طلب غياب"):
    reason = discord.ui.TextInput(label="السبب", style=discord.TextStyle.paragraph, required=True, max_length=500)
    start_date = discord.ui.TextInput(label="تاريخ البداية", placeholder="مثال: 2026-04-16", required=True)
    end_date = discord.ui.TextInput(label="تاريخ النهاية", placeholder="مثال: 2026-04-20", required=True)

    async def on_submit(self, interaction: discord.Interaction):
        request_id = str(discord.utils.time_snowflake(discord.utils.utcnow()))
        channel = await get_request_channel()
        if not channel: return await interaction.response.send_message("روم استقبال الطلبات غير موجود.", ephemeral=True)

        embed = absence_request_embed(interaction.user, str(self.reason), str(self.start_date), str(self.end_date))
        msg = await channel.send(embed=embed, view=AbsenceApprovalView(request_id, interaction.user.id))

        absence_store[request_id] = {
            "user_id": interaction.user.id, "reason": str(self.reason),
            "start_date": str(self.start_date), "end_date": str(self.end_date),
            "status": "pending", "message_id": msg.id
        }
        save_json(ABSENCE_STORE_FILE, absence_store)
        await interaction.response.send_message("تم إرسال طلب الإجازة الخاص بك بنجاح ✅", ephemeral=True)
        await safe_dm(interaction.user, content="تم ارسال طلبك سوف يتم الرد عليك من قبل الادارة العليا", view=AbsenceActionView(request_id))

class AbsenceActionView(discord.ui.View):
    def __init__(self, request_id: str):
        super().__init__(timeout=None)
        self.request_id = request_id
        
        btn_ext = discord.ui.Button(label="تمديد الإجازة", emoji="🟡", style=discord.ButtonStyle.secondary, custom_id=f"abs_ext_{request_id}")
        btn_ext.callback = self.extend
        self.add_item(btn_ext)
        
        btn_ret = discord.ui.Button(label="عودة من الإجازة", emoji="📌", style=discord.ButtonStyle.primary, custom_id=f"abs_ret_{request_id}")
        btn_ret.callback = self.ret
        self.add_item(btn_ret)
        
        btn_can = discord.ui.Button(label="إلغاء الطلب", emoji="⛔", style=discord.ButtonStyle.danger, custom_id=f"abs_can_{request_id}")
        btn_can.callback = self.cancel
        self.add_item(btn_can)

    async def extend(self, interaction: discord.Interaction):
        data = absence_store.get(self.request_id)
        if not data or interaction.user.id != data["user_id"]: return await interaction.response.send_message("Not yours.", ephemeral=True)
        if data.get("status") != "approved": return await interaction.response.send_message("Wait for approval first.", ephemeral=True)
        
        class ExtModal(discord.ui.Modal, title="تمديد الإجازة"):
            new_end = discord.ui.TextInput(label="تاريخ النهاية الجديد", required=True)
            reason = discord.ui.TextInput(label="السبب", style=discord.TextStyle.paragraph, required=True)
            async def on_submit(self, inter: discord.Interaction):
                old = data["end_date"]
                data["end_date"] = str(self.new_end)
                absence_store[self.request_id] = data
                save_json(ABSENCE_STORE_FILE, absence_store)
                ch = await get_request_channel()
                if ch:
                    embed = absence_extend_embed(inter.user.mention, inter.user.id, old, str(self.new_end), str(self.reason))
                    class ExtDecView(discord.ui.View):
                        def __init__(self, req_id):
                            super().__init__(timeout=None)
                            b1 = discord.ui.Button(label="قبول", style=discord.ButtonStyle.success)
                            b1.callback = lambda i: self.decide(i, "approved")
                            self.add_item(b1)
                            b2 = discord.ui.Button(label="رفض", style=discord.ButtonStyle.danger)
                            b2.callback = lambda i: self.decide(i, "rejected")
                            self.add_item(b2)
                        async def decide(self, i: discord.Interaction, stat: str):
                            if not is_support_staff(i.user): return await i.response.send_message("No perm.", ephemeral=True)
                            await safe_dm(inter.user, content=f"تم {'قبول' if stat=='approved' else 'رفض'} تمديد الإجازة.")
                            for c in self.children: c.disabled = True
                            emb = i.message.embeds[0]
                            emb.set_field_at(len(emb.fields)-1, name="الحالة", value=stat, inline=False)
                            await i.response.edit_message(embed=emb, view=self)
                    await ch.send(embed=embed, view=ExtDecView(self.request_id))
                await inter.response.send_message("Sent.", ephemeral=True)
        await interaction.response.send_modal(ExtModal())

    async def ret(self, interaction: discord.Interaction):
        data = absence_store.get(self.request_id)
        if not data or interaction.user.id != data["user_id"]: return await interaction.response.send_message("Not yours.", ephemeral=True)
        ch = await get_request_channel()
        if ch: await ch.send(f"{interaction.user.mention} عاد من الإجازة.")
        data["status"] = "returned"
        save_json(ABSENCE_STORE_FILE, absence_store)
        disable_view(self)
        await interaction.response.edit_message(view=self)
        await interaction.followup.send("Welcome back!", ephemeral=True)

    async def cancel(self, interaction: discord.Interaction):
        data = absence_store.get(self.request_id)
        if not data or interaction.user.id != data["user_id"]: return await interaction.response.send_message("Not yours.", ephemeral=True)
        ch = await get_request_channel()
        if ch and data.get("message_id"):
            try:
                m = await ch.fetch_message(data["message_id"])
                await m.delete()
            except: pass
        absence_store.pop(self.request_id, None)
        save_json(ABSENCE_STORE_FILE, absence_store)
        disable_view(self)
        await interaction.response.edit_message(view=self)
        await interaction.followup.send("Canceled.", ephemeral=True)

class AbsenceApprovalView(discord.ui.View):
    def __init__(self, request_id: str, user_id: int):
        super().__init__(timeout=None)
        self.request_id = request_id
        self.user_id = user_id
        
        btn_acc = discord.ui.Button(label="قبول", emoji="✅", style=discord.ButtonStyle.success, custom_id=f"abs_acc_{request_id}")
        btn_acc.callback = self.approve
        self.add_item(btn_acc)
        
        btn_rej = discord.ui.Button(label="رفض", emoji="❌", style=discord.ButtonStyle.danger, custom_id=f"abs_rej_{request_id}")
        btn_rej.callback = self.reject
        self.add_item(btn_rej)

    async def approve(self, interaction: discord.Interaction):
        if not is_support_staff(interaction.user): return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        data = absence_store.get(self.request_id)
        if data:
            data["status"] = "approved"
            save_json(ABSENCE_STORE_FILE, absence_store)
            member = interaction.guild.get_member(self.user_id)
            if member: await safe_dm(member, content="تمت الموافقة على طلب الغياب الخاص بك بنجاح. ✅", view=AbsenceActionView(self.request_id))
        disable_view(self)
        emb = interaction.message.embeds[0]
        emb.set_field_at(len(emb.fields)-1, name="الحالة", value="موافق عليه", inline=False)
        await interaction.response.edit_message(embed=emb, view=self)

    async def reject(self, interaction: discord.Interaction):
        if not is_support_staff(interaction.user): return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        data = absence_store.get(self.request_id)
        if data:
            data["status"] = "rejected"
            save_json(ABSENCE_STORE_FILE, absence_store)
            member = interaction.guild.get_member(self.user_id)
            if member: await safe_dm(member, content="تم رفض طلب الغياب الخاص بك. ❌")
        disable_view(self)
        emb = interaction.message.embeds[0]
        emb.set_field_at(len(emb.fields)-1, name="الحالة", value="مرفوض", inline=False)
        await interaction.response.edit_message(embed=emb, view=self)


# ==========================================================
# SUGGESTION SYSTEM
# ==========================================================
class SuggestionView(discord.ui.View):
    def __init__(self, suggestion_id: str, disabled: bool = False):
        super().__init__(timeout=None)
        self.suggestion_id = suggestion_id

        upvote_btn = discord.ui.Button(label="👍", style=discord.ButtonStyle.secondary, custom_id=f"sug_up_{suggestion_id}")
        upvote_btn.callback = self.upvote_callback
        upvote_btn.disabled = disabled
        self.add_item(upvote_btn)

        downvote_btn = discord.ui.Button(label="👎", style=discord.ButtonStyle.secondary, custom_id=f"sug_down_{suggestion_id}")
        downvote_btn.callback = self.downvote_callback
        downvote_btn.disabled = disabled
        self.add_item(downvote_btn)

        accept_btn = discord.ui.Button(label="قبول", style=discord.ButtonStyle.success, custom_id=f"sug_acc_{suggestion_id}")
        accept_btn.callback = self.accept_callback
        accept_btn.disabled = disabled
        self.add_item(accept_btn)

        reject_btn = discord.ui.Button(label="رفض", style=discord.ButtonStyle.danger, custom_id=f"sug_rej_{suggestion_id}")
        reject_btn.callback = self.reject_callback
        reject_btn.disabled = disabled
        self.add_item(reject_btn)

    async def update_votes(self, interaction: discord.Interaction, vote_type: str):
        data = suggestions_store.get(self.suggestion_id)
        if not data:
            return await interaction.response.send_message("الاقتراح غير موجود.", ephemeral=True)
        user_id = str(interaction.user.id)
        other_type = "downvotes" if vote_type == "upvotes" else "upvotes"
        if user_id in data[other_type]: del data[other_type][user_id]
        if user_id in data[vote_type]: del data[vote_type][user_id]
        else: data[vote_type][user_id] = True
        suggestions_store[self.suggestion_id] = data
        save_json(SUGGESTION_STORE_FILE, suggestions_store)

        guild = interaction.guild
        member = guild.get_member(data["author_id"])
        if not member:
            try: member = await guild.fetch_member(data["author_id"])
            except: member = interaction.user
        embed = suggestion_embed(data["text"], member, data["status"], len(data["upvotes"]), len(data["downvotes"]))
        await interaction.response.edit_message(embed=embed, view=self)

    async def upvote_callback(self, interaction: discord.Interaction):
        await self.update_votes(interaction, "upvotes")

    async def downvote_callback(self, interaction: discord.Interaction):
        await self.update_votes(interaction, "downvotes")

    async def decide(self, interaction: discord.Interaction, status: str):
        if not is_support_staff(interaction.user):
            return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
        data = suggestions_store.get(self.suggestion_id)
        if not data:
            return await interaction.response.send_message("الاقتراح غير موجود.", ephemeral=True)
        data["status"] = status
        suggestions_store[self.suggestion_id] = data
        save_json(SUGGESTION_STORE_FILE, suggestions_store)

        for child in self.children: child.disabled = True
        guild = interaction.guild
        member = guild.get_member(data["author_id"])
        if not member:
            try: member = await guild.fetch_member(data["author_id"])
            except: member = interaction.user
        embed = suggestion_embed(data["text"], member, data["status"], len(data["upvotes"]), len(data["downvotes"]))
        await interaction.response.edit_message(embed=embed, view=self)

    async def accept_callback(self, interaction: discord.Interaction):
        await self.decide(interaction, "accepted")

    async def reject_callback(self, interaction: discord.Interaction):
        await self.decide(interaction, "rejected")


# ==========================================================
# PANELS DEPLOY & EVENTS
# ==========================================================
async def ensure_panel(channel_id: int, key: str, embed: discord.Embed, view: discord.ui.View):
    channel = await get_panel_channel(channel_id)
    if not channel: return
    ex_id = panel_store.get(key)
    if ex_id:
        try:
            m = await channel.fetch_message(ex_id)
            return await m.edit(embed=embed, view=view)
        except: pass
    m = await channel.send(embed=embed, view=view)
    panel_store[key] = m.id
    save_json(PANEL_STORE_FILE, panel_store)

@bot.event
async def on_ready():
    await ensure_panel(TICKET_PANEL_CHANNEL_ID, "ticket_main_panel", ticket_panel_embed(), TicketMainPanelView())
    await ensure_panel(SERVER_PANEL_CHANNEL_ID, "server_main_panel", server_panel_embed(), ServerPanelView())
    await ensure_panel(ABSENCE_PANEL_CHANNEL_ID, "absence_main_panel", absence_panel_embed(), AbsencePanelView())
    await ensure_panel(ADMIN_PANEL_CHANNEL_ID, "admin_main_panel", admin_panel_embed(), AdminPanelView())
    
    em_app = discord.Embed(title="TurkixG1 Team Application", description="• Select your department from the menu below to start your application.\n• Departments available:\n  o Discord Staff\n  o Kick Staff", color=GREY)
    em_app.set_author(name="Turki System", icon_url=LOGO_URL)
    em_app.set_image(url=BANNER_URL)
    await ensure_panel(APP_MAIN_PANEL_ROOM, "app_panel", em_app, AppDropdownView())

    em_log = discord.Embed(title="Admins Login / Logout", description="• Login : تسجيل الدخول\n• Logout : تسجيل الخروج", color=GREY).set_image(url=BANNER_URL)
    await ensure_panel(LOGIN_ROOM_ID, "login_panel", em_log, LoginView())

    em_pts = discord.Embed(title="Staff Points Panel", description="تابع نقاطك والترتيب العام من هنا.", color=GREY).set_image(url=BANNER_URL)
    await ensure_panel(STAFF_POINTS_ROOM, "staff_pts", em_pts, StaffPointsView())

    em_adm = discord.Embed(title="Admin Points Management", description="لوحة تحكم النقاط (للإدارة العليا فقط).", color=GREY).set_image(url=BANNER_URL)
    await ensure_panel(ADMIN_CONTROL_ROOM, "admin_pts", em_adm, AdminManagePointsView())
    
    await assign_default_roles_to_all_members()
    
    try:
        guild = discord.Object(id=GUILD_ID)
        bot.tree.copy_global_to(guild=guild)
        await bot.tree.sync(guild=guild)
        logging.info("✅ تم تفعيل وتحديث أوامر السلاش بنجاح!")
    except Exception as e: 
        logging.error(f"❌ حدث خطأ أثناء تحديث أوامر السلاش: {e}")
        
    logging.info(f"Logged in as {bot.user} - Fully Integrated Ultimate Version is Ready.")

@bot.event
async def on_member_join(member: discord.Member):
    ch = member.guild.get_channel(WELCOME_CHANNEL_ID)
    if ch: await ch.send(embed=welcome_embed(member))
    await assign_default_roles_to_member(member)

@bot.event
async def on_message(message: discord.Message):
    if message.author.bot or message.guild is None: return
    content_lower = message.content.lower()

    if str(message.channel.id) in tickets_store:
        if message.author.id == tickets_store[str(message.channel.id)]['owner_id']:
            tickets_store[str(message.channel.id)]['has_responded'] = True
            save_json(TICKET_STORE_FILE, tickets_store)

    if "السلام عليكم" in content_lower:
        emoji = get_guild_emoji(message.guild, WA_ALAYKUM_EMOJI_ID, "🌹")
        await message.channel.send(f"وعليكم السلام ورحمة الله وبركاته {emoji}")
    elif "برب" in content_lower:
        emoji = get_guild_emoji(message.guild, BRB_EMOJI_ID, "⏳")
        await message.channel.send(f"تيت لا تتأخر {emoji}")

    if message.channel.id == SUGGESTION_CHANNEL_ID and not message.content.startswith("!"):
        suggestion_text = message.content.strip()
        if not suggestion_text:
            try: await message.delete()
            except: pass
            return
        try: await message.delete()
        except: pass
        sug_id = str(discord.utils.time_snowflake(discord.utils.utcnow()))
        embed = suggestion_embed(suggestion_text, message.author)
        view = SuggestionView(sug_id)
        orig_msg = await message.channel.send(embed=embed, view=view)
        mirror_ch = message.guild.get_channel(SUGGESTION_MIRROR_CHANNEL_ID)
        if isinstance(mirror_ch, discord.TextChannel):
            await mirror_ch.send(mention_channel(SUGGESTION_CHANNEL_ID))
            await mirror_ch.send(embed=embed, view=view)
        suggestions_store[sug_id] = {
            "author_id": message.author.id, "text": suggestion_text, "status": "pending",
            "upvotes": {}, "downvotes": {}
        }
        save_json(SUGGESTION_STORE_FILE, suggestions_store)
        return

    await bot.process_commands(message)

# ==========================================================
# COMMANDS
# ==========================================================
@bot.tree.command(name="say", description="Send a message to a channel.")
@app_commands.describe(channel="الروم", message="الرسالة")
async def slash_say(interaction: discord.Interaction, channel: discord.TextChannel, message: str):
    if not is_support_staff(interaction.user): return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
    try:
        await channel.send(message)
        await interaction.response.send_message("تم الإرسال بنجاح ✅", ephemeral=True)
    except: await interaction.response.send_message("فشل الإرسال ❌", ephemeral=True)

@bot.tree.command(name="setup_panels", description="Refresh main panels.")
async def slash_setup_panels(interaction: discord.Interaction):
    if not is_support_staff(interaction.user): return await interaction.response.send_message(embed=permission_denied_embed(), ephemeral=True)
    await ensure_panel(TICKET_PANEL_CHANNEL_ID, "ticket_main_panel", ticket_panel_embed(), TicketMainPanelView())
    await ensure_panel(SERVER_PANEL_CHANNEL_ID, "server_main_panel", server_panel_embed(), ServerPanelView())
    await ensure_panel(ABSENCE_PANEL_CHANNEL_ID, "absence_main_panel", absence_panel_embed(), AbsencePanelView())
    await ensure_panel(ADMIN_PANEL_CHANNEL_ID, "admin_main_panel", admin_panel_embed(), AdminPanelView())
    await interaction.response.send_message("Panels refreshed.", ephemeral=True)

@bot.tree.command(name="clean", description="مسح الرسائل في الروم الحالي")
@app_commands.checks.has_permissions(manage_messages=True)
async def clean_chat(interaction: discord.Interaction, amount: int = 100):
    await interaction.response.defer(ephemeral=True)
    d = await interaction.channel.purge(limit=amount)
    await interaction.followup.send(f"تم تنظيف {len(d)} رسالة بنجاح.")

@bot.tree.command(name="call", description="تنبيه عضو بخصوص تذكرته المفتوحة")
async def call_user(interaction: discord.Interaction, user: discord.Member):
    if not is_ticket_staff(interaction.user): return await interaction.response.send_message("No permission.", ephemeral=True)
    em = discord.Embed(title="Call From TurkixG1 ™", description="لديك تذكرة مفتوحة وتم الرد عليها. يمكنك الذهاب للتذكرة من خلال الزر بالأسفل.", color=GREY)
    em.add_field(name="⏳ | Timer For Auto Close", value="يجب الرد لتجنب الإغلاق")
    em.set_author(name="Turki System", icon_url=LOGO_URL)
    em.set_image(url=BANNER_URL)
    v = discord.ui.View().add_item(discord.ui.Button(label="View The Ticket", url=interaction.channel.jump_url))
    await safe_dm(user, embed=em, view=v)
    await interaction.response.send_message(f"تم تنبيه {user.mention} في الخاص.")

@bot.tree.command(name="top_online", description="عرض أكثر الإداريين قضاءً لساعات العمل")
async def top_online(interaction: discord.Interaction):
    st = sorted(staff_data.items(), key=lambda x: x[1].get('total_time', 0), reverse=True)[:10]
    desc = "\n".join([f"🏅 <@{u}> : {int(d.get('total_time',0)//3600)}h - {int((d.get('total_time',0)%3600)//60)}m" for u, d in st]) or "لا بيانات."
    em = discord.Embed(title="🏆 Hours Service For Staff", description=f"🔹 List of The Most Distinguished Members\n\n**List:**\n{desc}", color=GREY)
    em.set_footer(text="Powered By [ Nyx ] | Page 1/1")
    await interaction.response.send_message(embed=em)

@bot.tree.command(name="about_the_admin", description="عرض جميع معلومات وسجلات الإداري")
@app_commands.checks.has_role(MASTER_ADMIN_ROLE_ID)
async def about_admin(interaction: discord.Interaction, admin_user: discord.Member):
    d = staff_data.get(str(admin_user.id), {})
    t = d.get('total_time', 0)
    em = discord.Embed(title=f"Staff Profile: {admin_user.display_name}", color=GREY)
    em.add_field(name="Points", value=f"{d.get('points',0)}", inline=True)
    em.add_field(name="Tickets Handled", value=f"{d.get('tickets',0)}", inline=True)
    em.add_field(name="Total Work Hours", value=f"{int(t//3600)}h {int((t%3600)//60)}m", inline=True)
    em.set_thumbnail(url=admin_user.display_avatar.url)
    em.set_image(url=BANNER_URL)
    await interaction.response.send_message(embed=em)

# ==========================================================
# RUN
# ==========================================================
if __name__ == "__main__":
    if not TOKEN: raise RuntimeError("DISCORD_TOKEN environment variable is missing.")
    bot.run(TOKEN)