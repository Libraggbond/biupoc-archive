---
title: Telegram Desktop 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Telegram Desktop
published: '2024-04-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JKajEXWFgZHtbL4ECGJsOiplsdWQw_Lxap_8quoIVNT8qRwiH_R-FOi_Qmo609Fa5IgYJ_C_dVIFnTZtTtGKCIjvlmc
references:
- https://www.sentinelone.com/vulnerability-database/cve-2026-7701/
- https://infosecwriteups.com/typo-trouble-exploring-the-telegram-python-rce-vulnerability-b7bc8a12c9ba
- https://medium.com/@0xrave/how-a-simple-typo-in-telegrams-code-unleashed-remote-code-execution-fdc5156994e6
- https://x.com/DarkWebInformer/status/1951302045585002626
- https://beyondmachines.net/event_details/possible-rce-flaw-in-telegram-desktop-app-disable-auto-download-z-m-u-c-h
- https://www.wublock123.com/index.php?m=content&c=index&a=show&catid=46&id=25774
- https://www.binance.com/lo-LA/square/post/6536115626738
- https://news.ycombinator.com/item?id=39978377
- https://positive.security/blog/url-open-rce
- https://blog.cschad.com/cti/telegram-desktop-zero-day-24-04-11/
- https://cryptorank.io/news/feed/d3166-telegram-debunks-reported-vulnerability-in-desktop-app-confirms-mobile-security
- https://www.ctfiot.com/173475.html
- https://www.zero-day.cz/database/485/
- https://www.exploit-db.com/exploits/50247
- https://nvd.nist.gov/vuln/detail/CVE-2021-47793
- https://www.bannedbook.org/bnews/itnews/20240410/2022974.html
- https://www.secrss.com/articles/68394
- https://feedly.com/cve/vendors/telegram
- https://app.opencve.io/cve/?product=telegram_desktop&vendor=telegram
- https://www.bleepingcomputer.com/news/security/telegram-fixes-windows-app-zero-day-used-to-launch-python-scripts/
- https://www.redhotcyber.com/en/post/just-one-telegram-sticker-can-hack-you-the-critical-9-8-rce-vulnerability-still-has-no-patch/
- https://cybernews.com/security/telegram-zero-click-vulnerability-animated-stickers/
- https://www.scworld.com/brief/new-critical-telegram-zero-click-issue-threatens-total-device-compromise
- https://github.com/gameworkerkim/Telegram-0-Click-RCE-SECURITY-VULNERABILITY-ANALYSIS-REPORT/blob/main/Telegram%200-Click%20RCE_ENG.md
- https://securelist.com/zero-day-vulnerability-in-telegram/83800/
- https://www.linkedin.com/posts/misaylor_telegram-messenger-vulnerability-risks-activity-7184245028016332800-hUxW
- https://www.binance.com/en/square/post/6739211355322
- https://thecyberexpress.com/telegram-vulnerability-refutes-certik-alert/
- https://cryptoslate.com/telegram-debunks-reported-vulnerability-in-desktop-app-confirms-mobile-security/
- https://discuss.techlore.tech/t/potential-vulnerability-in-telegram-desktop-rce-through-media-files/8064
---

# Telegram Desktop 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JKajEXWFgZHtbL4ECGJsOiplsdWQw_Lxap_8quoIVNT8qRwiH_R-FOi_Qmo609Fa5IgYJ_C_dVIFnTZtTtGKCIjvlmc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Telegram Desktop
- **收录日期**：2024-04-12
- **PoC 状态**：Not yet public

## 描述

Telegram Desktop 存在远程代码执行漏洞，攻击者可通过某种方式向目标发送pyzw文件伪装成视频文件，在客户端默认配置下会自动下载文件，用户点击后将导致命令执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2026-7701/
- https://infosecwriteups.com/typo-trouble-exploring-the-telegram-python-rce-vulnerability-b7bc8a12c9ba
- https://medium.com/@0xrave/how-a-simple-typo-in-telegrams-code-unleashed-remote-code-execution-fdc5156994e6
- https://x.com/DarkWebInformer/status/1951302045585002626
- https://beyondmachines.net/event_details/possible-rce-flaw-in-telegram-desktop-app-disable-auto-download-z-m-u-c-h
- https://www.wublock123.com/index.php?m=content&c=index&a=show&catid=46&id=25774
- https://www.binance.com/lo-LA/square/post/6536115626738
- https://news.ycombinator.com/item?id=39978377
- https://positive.security/blog/url-open-rce
- https://blog.cschad.com/cti/telegram-desktop-zero-day-24-04-11/
- https://cryptorank.io/news/feed/d3166-telegram-debunks-reported-vulnerability-in-desktop-app-confirms-mobile-security
- https://www.ctfiot.com/173475.html
- https://www.zero-day.cz/database/485/
- https://www.exploit-db.com/exploits/50247
- https://nvd.nist.gov/vuln/detail/CVE-2021-47793
- https://www.bannedbook.org/bnews/itnews/20240410/2022974.html
- https://www.secrss.com/articles/68394
- https://feedly.com/cve/vendors/telegram
- https://app.opencve.io/cve/?product=telegram_desktop&vendor=telegram
- https://www.bleepingcomputer.com/news/security/telegram-fixes-windows-app-zero-day-used-to-launch-python-scripts/
- https://www.redhotcyber.com/en/post/just-one-telegram-sticker-can-hack-you-the-critical-9-8-rce-vulnerability-still-has-no-patch/
- https://cybernews.com/security/telegram-zero-click-vulnerability-animated-stickers/
- https://www.scworld.com/brief/new-critical-telegram-zero-click-issue-threatens-total-device-compromise
- https://github.com/gameworkerkim/Telegram-0-Click-RCE-SECURITY-VULNERABILITY-ANALYSIS-REPORT/blob/main/Telegram%200-Click%20RCE_ENG.md
- https://securelist.com/zero-day-vulnerability-in-telegram/83800/
- https://www.linkedin.com/posts/misaylor_telegram-messenger-vulnerability-risks-activity-7184245028016332800-hUxW
- https://www.binance.com/en/square/post/6739211355322
- https://thecyberexpress.com/telegram-vulnerability-refutes-certik-alert/
- https://cryptoslate.com/telegram-debunks-reported-vulnerability-in-desktop-app-confirms-mobile-security/
- https://discuss.techlore.tech/t/potential-vulnerability-in-telegram-desktop-rce-through-media-files/8064
