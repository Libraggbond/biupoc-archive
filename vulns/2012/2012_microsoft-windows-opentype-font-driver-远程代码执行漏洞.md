---
title: Microsoft Windows OpenType Font Driver 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2012-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6zokysRjSkPuy-U3LY0hOI4yCevYNE7Ty2r2l4xkbiGpsbxGGvh48z0oYooOCJiNEcHwUQgAvbdzayl21_bp2ocTWGDqnJjdO_Viwjiqw8nkdjqZ904KJc0g
references:
- https://support.microsoft.com/zh-cn/topic/ms10-091-opentype-%E5%AD%97%E4%BD%93-otf-%E6%A0%BC%E5%BC%8F%E9%A9%B1%E5%8A%A8%E7%A8%8B%E5%BA%8F%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-f718ac75-3308-e6b6-bc0e-41cc92292c28
- https://www.hkcert.org/tc/security-bulletin/microsoft-font-driver-remote-code-execution-vulnerability
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-078
- https://support.microsoft.com/zh-cn/topic/ms15-078-microsoft-%E5%AD%97%E4%BD%93%E9%A9%B1%E5%8A%A8%E7%A8%8B%E5%BA%8F%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-7-%E6%9C%88-16-%E6%97%A5-f13a3893-e03d-dce7-579a-84c7b4824ba3
- https://www.cnblogs.com/mrhonest/p/10907068.html
- https://nvd.nist.gov/vuln/detail/CVE-2015-2426
- https://www.tenable.com/plugins/nessus/83440
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=706
- https://www.h3c.com/cn/d_201102/709183_30003_0.htm
- https://www.netentsec.com/support/show-loopholeupgrade-3193.html
---

# Microsoft Windows OpenType Font Driver 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6zokysRjSkPuy-U3LY0hOI4yCevYNE7Ty2r2l4xkbiGpsbxGGvh48z0oYooOCJiNEcHwUQgAvbdzayl21_bp2ocTWGDqnJjdO_Viwjiqw8nkdjqZ904KJc0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2012-12-12
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 Microsoft Windows XP SP2和SP3，Windows Server 2003 SP2，Windows Vista SP2，Windows Server 2008 SP2，R2，R2 SP1，Windows 7 Gold和SP1，Windows 8，Windows Server 2012，Windows RT版本中的kernel-mode驱动程序中的OpenType Font (OTF)驱动程序中存在漏洞。通过特制的OpenType字体文件，远程攻击者利用该漏洞执行任意代码，又名‘OpenType字体解析漏洞’。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/ms10-091-opentype-%E5%AD%97%E4%BD%93-otf-%E6%A0%BC%E5%BC%8F%E9%A9%B1%E5%8A%A8%E7%A8%8B%E5%BA%8F%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-f718ac75-3308-e6b6-bc0e-41cc92292c28
- https://www.hkcert.org/tc/security-bulletin/microsoft-font-driver-remote-code-execution-vulnerability
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-078
- https://support.microsoft.com/zh-cn/topic/ms15-078-microsoft-%E5%AD%97%E4%BD%93%E9%A9%B1%E5%8A%A8%E7%A8%8B%E5%BA%8F%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-7-%E6%9C%88-16-%E6%97%A5-f13a3893-e03d-dce7-579a-84c7b4824ba3
- https://www.cnblogs.com/mrhonest/p/10907068.html
- https://nvd.nist.gov/vuln/detail/CVE-2015-2426
- https://www.tenable.com/plugins/nessus/83440
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=706
- https://www.h3c.com/cn/d_201102/709183_30003_0.htm
- https://www.netentsec.com/support/show-loopholeupgrade-3193.html
