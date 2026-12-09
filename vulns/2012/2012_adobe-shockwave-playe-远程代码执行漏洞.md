---
title: Adobe Shockwave Playe 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: adobe
product: Adobe Shockwave Player
published: '2012-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kdi8pU-0MOot9wUXnp95bzjtPxZPa9lNaj8C3I66IRAOdRr_q0JV4LNnhcm6ze6zIPVgYZRXaDRyvgxbF8KNCjCD1XI-lzw5-w
references:
- https://helpx.adobe.com/security/products/shockwave/apsb17-18.html
- https://www.hkcert.org/security-bulletin/adobe-shockwave-player-remote-code-execution-vulnerability
- https://mycert.org.my/portal/advisory?id=MA-253.102010
- https://cert.europa.eu/publications/security-advisories/2012-0017/
- https://thehackernews.com/2014/02/Adobe-Shockwave-Player-Critical-Remote-Code-Execution-Vulnerabilities.html
- https://www.computerworld.com/article/1384167/adobe-patches-a-critical-vulnerability-in-shockwave-player.html
- https://www.theregister.com/2010/10/21/adobe_shockwave_vulnerability/
- https://helpx.adobe.com/security/products/shockwave/apsb14-06.html
- https://nvd.nist.gov/vuln/detail/cve-2010-0130
- https://www.cvedetails.com/version/683165/Adobe-Shockwave-Player--.html
- https://helpx.adobe.com/security/products/shockwave/apsb19-20.html
- https://www.tenable.com/plugins/nessus/85882
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-1670
- https://www.h3c.com/cn/d_201511/896823_30003_0.htm
---

# Adobe Shockwave Playe 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kdi8pU-0MOot9wUXnp95bzjtPxZPa9lNaj8C3I66IRAOdRr_q0JV4LNnhcm6ze6zIPVgYZRXaDRyvgxbF8KNCjCD1XI-lzw5-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Adobe Shockwave Player
- **收录日期**：2012-12-20
- **PoC 状态**：Not yet public

## 描述

Adobe Shockwave Player是美国奥多比（Adobe）公司的一款多媒体播放器产品，它能够将Adobe Director（一款多媒体制作软件）制作的应用程序发布到互联网上，安装有Shockwave插件的浏览器可对其进行浏览。 Adobe Shockwave Player 11.6.8.638之前版本中存在漏洞。通过包含Xtra URL的Shockwave影片(如过期的Xtra URL），远程攻击者利用该漏洞触发安全人员签名的Xtras。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://helpx.adobe.com/security/products/shockwave/apsb17-18.html
- https://www.hkcert.org/security-bulletin/adobe-shockwave-player-remote-code-execution-vulnerability
- https://mycert.org.my/portal/advisory?id=MA-253.102010
- https://cert.europa.eu/publications/security-advisories/2012-0017/
- https://thehackernews.com/2014/02/Adobe-Shockwave-Player-Critical-Remote-Code-Execution-Vulnerabilities.html
- https://www.computerworld.com/article/1384167/adobe-patches-a-critical-vulnerability-in-shockwave-player.html
- https://www.theregister.com/2010/10/21/adobe_shockwave_vulnerability/
- https://helpx.adobe.com/security/products/shockwave/apsb14-06.html
- https://nvd.nist.gov/vuln/detail/cve-2010-0130
- https://www.cvedetails.com/version/683165/Adobe-Shockwave-Player--.html
- https://helpx.adobe.com/security/products/shockwave/apsb19-20.html
- https://www.tenable.com/plugins/nessus/85882
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-1670
- https://www.h3c.com/cn/d_201511/896823_30003_0.htm
