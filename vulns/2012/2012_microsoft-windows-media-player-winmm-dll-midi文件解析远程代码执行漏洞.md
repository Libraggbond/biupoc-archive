---
title: Microsoft Windows Media Player ‘winmm.dll’ MIDI文件解析远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: microsoft
product: Windows
published: '2012-01-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MRQrD5TRRY3aCm5Wxa0lwOFM1cpxxKCp3lwnKO57kQMcEDb1TMSAAwlbdBCE1tQ1GD0DcY4-SLLoZXJGLpC7kzusDkXxp01a9My-_1ggLNW8hxV-Hrhk3lzgGpqFmM8bbtl7l_SPRwvLlPxMotE9klja
references:
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-004
- https://nvd.nist.gov/vuln/detail/CVE-2012-0003
- https://www.cnblogs.com/Ox9A82/p/5715006.html
- https://blog.csdn.net/abel_big_xu/article/details/123017691
- https://www.cnvd.org.cn/patchInfo/show/7273
- https://cve.imfht.com/detail/CVE-2012-0003
- https://zhuanlan.zhihu.com/p/106088185
- https://b1tg.github.io/post/cve-2012-0003-microsoft-windows-media-player-heap-overflow/
- https://www.exploit-db.com/exploits/18426
- https://www.cve.org/CVERecord?id=CVE-2012-0003
---

# Microsoft Windows Media Player ‘winmm.dll’ MIDI文件解析远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MRQrD5TRRY3aCm5Wxa0lwOFM1cpxxKCp3lwnKO57kQMcEDb1TMSAAwlbdBCE1tQ1GD0DcY4-SLLoZXJGLpC7kzusDkXxp01a9My-_1ggLNW8hxV-Hrhk3lzgGpqFmM8bbtl7l_SPRwvLlPxMotE9klja) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Windows
- **收录日期**：2012-01-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。Windows Media Player是系统的多媒体播放组件。 WMP在处理畸形结构的MIDI数据时存在内存破坏漏洞。远程攻击者可利用该漏洞通过诱使用户访问恶意网页控制用户系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-004
- https://nvd.nist.gov/vuln/detail/CVE-2012-0003
- https://www.cnblogs.com/Ox9A82/p/5715006.html
- https://blog.csdn.net/abel_big_xu/article/details/123017691
- https://www.cnvd.org.cn/patchInfo/show/7273
- https://cve.imfht.com/detail/CVE-2012-0003
- https://zhuanlan.zhihu.com/p/106088185
- https://b1tg.github.io/post/cve-2012-0003-microsoft-windows-media-player-heap-overflow/
- https://www.exploit-db.com/exploits/18426
- https://www.cve.org/CVERecord?id=CVE-2012-0003
