---
title: Adobe Flash Player对象处理远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: adobe
product: Adobe Flash Player
published: '2011-04-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5dYxxNxHW-CRPz1XUnwC-QZcDZDmS3T7271VtM2eDLSmaRRzqw85aN3E6YsmxI5amapuQva_2v2d25U2OrfLEKnrb8Wjx61PafDSR_AeJWMw
references:
- https://blog.csdn.net/k6l7m8n9/article/details/153045216
- https://www.anquanke.com/post/id/97482
- https://bbs.kanxue.com/thread-156124.htm
- https://www.secrss.com/articles/6582
- https://blog.nsfocus.net/adobe-flash-player-flaw-technical-analysis-treatment-suggestions/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Adobe%20Flash%20Player/%EF%BC%88CVE-2018-4878%EF%BC%89Adobe%20Flash%20Player%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://it.szu.edu.cn/info/1066/12892.htm
- https://www.pku-exploit.com/files/paper45.pdf
- https://www.hkcert.org/tc/security-bulletin/adobe-flash-player-remote-code-execution-vulnerability-4
- https://cloud.tencent.com/developer/article/1677479
- https://www.h3c.com/cn/d_201802/1062370_30003_0.htm
- https://www.anquanke.com/post/id/97383
- https://cn.t00ls.com/articles-48672.html
- https://nvd.nist.gov/vuln/detail/cve-2018-4878
- https://nsfocusglobal.com/adobe-flash-player-remote-code-execution-vulnerability-threat-alert/
- https://www.exploit-db.com/exploits/30288
---

# Adobe Flash Player对象处理远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5dYxxNxHW-CRPz1XUnwC-QZcDZDmS3T7271VtM2eDLSmaRRzqw85aN3E6YsmxI5amapuQva_2v2d25U2OrfLEKnrb8Wjx61PafDSR_AeJWMw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Adobe Flash Player
- **收录日期**：2011-04-13
- **PoC 状态**：Not yet public

## 描述

Adobe Flash Player是一款非常流行的FLASH播放器。 Adobe Flash Player在对象类型的处理上存在远程代码执行漏洞，由于某个对象方法在被引用时没有正确识别对象的类型，导致远程攻击者可以利用此漏洞通过诱使用户访问包含恶意SWF文件的网页在用户系统上执行任意指令，从而完全控制受影响的系统。此漏洞可被用于执行挂马攻击，影响面和威胁程度都很高，需要引起用户高度重视。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/k6l7m8n9/article/details/153045216
- https://www.anquanke.com/post/id/97482
- https://bbs.kanxue.com/thread-156124.htm
- https://www.secrss.com/articles/6582
- https://blog.nsfocus.net/adobe-flash-player-flaw-technical-analysis-treatment-suggestions/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Adobe%20Flash%20Player/%EF%BC%88CVE-2018-4878%EF%BC%89Adobe%20Flash%20Player%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://it.szu.edu.cn/info/1066/12892.htm
- https://www.pku-exploit.com/files/paper45.pdf
- https://www.hkcert.org/tc/security-bulletin/adobe-flash-player-remote-code-execution-vulnerability-4
- https://cloud.tencent.com/developer/article/1677479
- https://www.h3c.com/cn/d_201802/1062370_30003_0.htm
- https://www.anquanke.com/post/id/97383
- https://cn.t00ls.com/articles-48672.html
- https://nvd.nist.gov/vuln/detail/cve-2018-4878
- https://nsfocusglobal.com/adobe-flash-player-remote-code-execution-vulnerability-threat-alert/
- https://www.exploit-db.com/exploits/30288
