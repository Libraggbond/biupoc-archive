---
title: Microsoft Windows OpenType Font (OTF)驱动程序无效数组远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2010-12-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fIDJSvyH39Yh3gVuksKojgb_vos2Va8PSd9LEm_IKzXebcHj18XmU3IixGS2F_8ijDraTFJjPPKxaIBtPjSOO4jAhh8eV4BZKcntbARCqtSQzPWUo_3auR5ya262fjiZrgjxtoRvroSxPAL80kJf1w
references:
- https://support.microsoft.com/en-us/topic/ms10-091-vulnerabilities-in-the-opentype-font-otf-format-driver-could-allow-remote-code-execution-f718ac75-3308-e6b6-bc0e-41cc92292c28
- https://www.cnblogs.com/mrhonest/p/10907068.html
- https://www.hkcert.org/tc/security-bulletin/microsoft-windows-opentype-font-stack-overflow-vulnerability
- https://support.microsoft.com/zh-cn/topic/ms15-078-microsoft-%E5%AD%97%E4%BD%93%E9%A9%B1%E5%8A%A8%E7%A8%8B%E5%BA%8F%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-7-%E6%9C%88-16-%E6%97%A5-f13a3893-e03d-dce7-579a-84c7b4824ba3
- https://www.tenable.com/plugins/nessus/51163
- https://www.cvedetails.com/microsoft-bulletin/ms10-091/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-026
- https://www.cnvd.org.cn/patchInfo/show/26488
- https://support.microsoft.com/zh-cn/topic/ms16-026-%E7%94%A8%E4%BA%8E%E4%BF%AE%E5%A4%8D%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81%E6%BC%8F%E6%B4%9E%E7%9A%84%E5%9B%BE%E5%BD%A2%E5%AD%97%E4%BD%93%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E7%A8%8B%E5%BA%8F-2016-%E5%B9%B4-3-%E6%9C%88-8-%E6%97%A5-5f984e1d-0282-3510-2258-b603da1c4350
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2010/ms10-078
---

# Microsoft Windows OpenType Font (OTF)驱动程序无效数组远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fIDJSvyH39Yh3gVuksKojgb_vos2Va8PSd9LEm_IKzXebcHj18XmU3IixGS2F_8ijDraTFJjPPKxaIBtPjSOO4jAhh8eV4BZKcntbARCqtSQzPWUo_3auR5ya262fjiZrgjxtoRvroSxPAL80kJf1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2010-12-17
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 Windows中自带的ATMFD Adobe字体驱动处理.OTF文件中的畸形CMAP目录项时存在漏洞，攻击者可将特制的OpenType字体保存在网络共享上，当用户浏览到Windows Explorer中的共享时，将触发受影响的控制路径，从而完全控制受影响的系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/en-us/topic/ms10-091-vulnerabilities-in-the-opentype-font-otf-format-driver-could-allow-remote-code-execution-f718ac75-3308-e6b6-bc0e-41cc92292c28
- https://www.cnblogs.com/mrhonest/p/10907068.html
- https://www.hkcert.org/tc/security-bulletin/microsoft-windows-opentype-font-stack-overflow-vulnerability
- https://support.microsoft.com/zh-cn/topic/ms15-078-microsoft-%E5%AD%97%E4%BD%93%E9%A9%B1%E5%8A%A8%E7%A8%8B%E5%BA%8F%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-7-%E6%9C%88-16-%E6%97%A5-f13a3893-e03d-dce7-579a-84c7b4824ba3
- https://www.tenable.com/plugins/nessus/51163
- https://www.cvedetails.com/microsoft-bulletin/ms10-091/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-026
- https://www.cnvd.org.cn/patchInfo/show/26488
- https://support.microsoft.com/zh-cn/topic/ms16-026-%E7%94%A8%E4%BA%8E%E4%BF%AE%E5%A4%8D%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81%E6%BC%8F%E6%B4%9E%E7%9A%84%E5%9B%BE%E5%BD%A2%E5%AD%97%E4%BD%93%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E7%A8%8B%E5%BA%8F-2016-%E5%B9%B4-3-%E6%9C%88-8-%E6%97%A5-5f984e1d-0282-3510-2258-b603da1c4350
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2010/ms10-078
