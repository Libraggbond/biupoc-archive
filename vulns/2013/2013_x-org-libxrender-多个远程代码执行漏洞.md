---
title: X.Org libXrender 多个远程代码执行漏洞
cve: ''
severity: 中危
type: 整数溢出
vendor: ''
product: X.Org libXrender
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/96h3R6xs6n90Xp1Lzp9a5UdZYJAYrM3ALCDnHFIMe2ToACYhUIqw34K5ZPsY6mMM19tbUhVqlywCUFJJRmFEsbZrD5Xbv61zRq0
references:
- https://zone.ci/aliyun/ali_nvd/202123.html
- http://202.112.51.190:8080/vulns/3?related=VHN-62003
- https://www.cvedetails.com/product/35368/X.org-Libxrender.html?vendor_id=88
- https://security.gentoo.org/glsa/201704-03
- https://www.securityweek.com/xorg-library-flaws-allow-privilege-escalation-dos-attacks/
- https://www.tenablecloud.cn/plugins/nessus/78411
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-08886
---

# X.Org libXrender 多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/96h3R6xs6n90Xp1Lzp9a5UdZYJAYrM3ALCDnHFIMe2ToACYhUIqw34K5ZPsY6mMM19tbUhVqlywCUFJJRmFEsbZrD5Xbv61zRq0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：整数溢出
- **影响产品**：X.Org libXrender
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

X.Org libXrender是X.Org基金会运作的一个Render扩展专属的轻量级的库接口。 X.org libXrender 0.9.7及更早版本中存在多个整数溢出漏洞。具有X servers权限的攻击者可通过与(1) XRender QueryFilters，(2) XRenderQueryFormats，以及(3) XRenderQueryPictIndexValues函数有关的向量利用该漏洞触发内存不足的分配和缓冲区溢出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/202123.html
- http://202.112.51.190:8080/vulns/3?related=VHN-62003
- https://www.cvedetails.com/product/35368/X.org-Libxrender.html?vendor_id=88
- https://security.gentoo.org/glsa/201704-03
- https://www.securityweek.com/xorg-library-flaws-allow-privilege-escalation-dos-attacks/
- https://www.tenablecloud.cn/plugins/nessus/78411
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-08886
