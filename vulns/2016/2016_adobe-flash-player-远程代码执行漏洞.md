---
title: Adobe Flash Player 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: adobe
product: Adobe Flash Player
published: '2016-11-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aQTCnOOtilbpDS-HjqKoj0Od9YHay9WNZQZ1ofWF_R03cut5XwA9bKT7EdZ7yozVbd7k9dFy9LX7OiDfXSfGH3Uw6hHbnQ
references:
- https://www.anquanke.com/post/id/97383
- https://blog.csdn.net/k6l7m8n9/article/details/153045216
- https://bbs.kanxue.com/thread-156124.htm
- https://www.h3c.com/cn/d_201802/1062370_30003_0.htm
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Adobe%20Flash%20Player/%EF%BC%88CVE-2018-4878%EF%BC%89Adobe%20Flash%20Player%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.secrss.com/articles/6582
- https://ti.qianxin.com/blog/articles/analysis-of-cve-2018-4878/
- https://nsfocusglobal.com/adobe-flash-player-remote-code-execution-vulnerability-threat-alert/
- https://nvd.nist.gov/vuln/detail/CVE-2018-4878
- https://helpx.adobe.com/security/products/flash-player/apsa18-01.html
- https://www.sentinelone.com/vulnerability-database/cve-2020-9633/
- https://nvd.nist.gov/vuln/detail/CVE-2015-0313
---

# Adobe Flash Player 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aQTCnOOtilbpDS-HjqKoj0Od9YHay9WNZQZ1ofWF_R03cut5XwA9bKT7EdZ7yozVbd7k9dFy9LX7OiDfXSfGH3Uw6hHbnQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Adobe Flash Player
- **收录日期**：2016-11-02
- **PoC 状态**：Not yet public

## 描述

Adobe Flash Player是美国奥多比（Adobe）公司的一款跨平台、基于浏览器的多媒体播放器产品。该产品支持跨屏幕和浏览器查看应用程序、内容和视频。 Adobe Flash Player中存在远程代码执行漏洞。攻击者可利用该漏洞控制受影响的系统。以下产品和版本受到影响：基于Windows和Macintosh平台上的Adobe Flash Player Desktop Runtime 23.0.0.185及之前的版本，基于Windows、Macintosh、Linux和Chrome OS平台上的Adobe Flash Player for Google Chrome 23.0.0.185及之前的版本，基于Windows 10和8.1平台上的Adobe Flash Player for Microsoft Edge和Internet Explorer 11 23.0.0.185及之前的版本，Adobe Flash Player for Linux 11.2.202.637及之前的版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquanke.com/post/id/97383
- https://blog.csdn.net/k6l7m8n9/article/details/153045216
- https://bbs.kanxue.com/thread-156124.htm
- https://www.h3c.com/cn/d_201802/1062370_30003_0.htm
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Adobe%20Flash%20Player/%EF%BC%88CVE-2018-4878%EF%BC%89Adobe%20Flash%20Player%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.secrss.com/articles/6582
- https://ti.qianxin.com/blog/articles/analysis-of-cve-2018-4878/
- https://nsfocusglobal.com/adobe-flash-player-remote-code-execution-vulnerability-threat-alert/
- https://nvd.nist.gov/vuln/detail/CVE-2018-4878
- https://helpx.adobe.com/security/products/flash-player/apsa18-01.html
- https://www.sentinelone.com/vulnerability-database/cve-2020-9633/
- https://nvd.nist.gov/vuln/detail/CVE-2015-0313
