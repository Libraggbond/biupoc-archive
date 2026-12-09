---
title: X.Org libX11 多个远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: X.Org libX11
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/68sBHXBAhJM_ldmWVZxia--JYz-WJ6vOaPilTFWUJpaZJIGRAWIGsiWGZoxytpDmYnl1GM0f5SV8z2igUONDRj3F5bh3lg
references:
- https://www.sentinelone.com/vulnerability-database/cve-2021-31535/
- https://jfrog.com/blog/xorg-libx11-vulns-cve-2023-43786-cve-2023-43787-part-two/
- https://nvd.nist.gov/vuln/detail/cve-2021-31535
- https://access.redhat.com/security/cve/cve-2021-31535
- https://jfrog.com/blog/xorg-libx11-vulns-cve-2023-43786-cve-2023-43787-part-one/
- https://nvd.nist.gov/vuln/detail/cve-2023-43787
- https://www.sentinelone.com/vulnerability-database/cve-2023-43787/
- https://lists.x.org/archives/xorg-announce/2023-October/003424.html
- https://zblog.zone.ci/?id=512322
- https://security.gentoo.org/glsa/202008-18
---

# X.Org libX11 多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/68sBHXBAhJM_ldmWVZxia--JYz-WJ6vOaPilTFWUJpaZJIGRAWIGsiWGZoxytpDmYnl1GM0f5SV8z2igUONDRj3F5bh3lg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：X.Org libX11
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

X.Org libX11是X.Org基金会运作的一个X11（X Window系统）客户端库。 X.org libX11 1.5.99.901 (1.6 RC1)以及更早版本中存在多个缓冲区溢出漏洞。具有X servers权限的攻击者可通过向(1) XAllocColorCells，(2) _XkbReadGetDeviceInfoReply，(3) _XkbReadGeomShapes，(4) _XkbReadGetGeometryReply，(5) _XkbReadKeySyms，(6) _XkbReadKeyActions，(7) _XkbReadKeyBehaviors，(8) _XkbReadModifierMap，(9) _XkbReadExplicitComponents，(10) _XkbReadVirtualModMap，(11) _XkbReadGetNamesReply，(12) _XkbReadGetMapReply，(13) _XimXGetReadData，(14) XListFonts，(15) XListExtensions以及(16) XGetFontPath函数发送特制的长度值或索引值，从而利用该漏洞导致拒绝服务（崩溃）亦有可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2021-31535/
- https://jfrog.com/blog/xorg-libx11-vulns-cve-2023-43786-cve-2023-43787-part-two/
- https://nvd.nist.gov/vuln/detail/cve-2021-31535
- https://access.redhat.com/security/cve/cve-2021-31535
- https://jfrog.com/blog/xorg-libx11-vulns-cve-2023-43786-cve-2023-43787-part-one/
- https://nvd.nist.gov/vuln/detail/cve-2023-43787
- https://www.sentinelone.com/vulnerability-database/cve-2023-43787/
- https://lists.x.org/archives/xorg-announce/2023-October/003424.html
- https://zblog.zone.ci/?id=512322
- https://security.gentoo.org/glsa/202008-18
