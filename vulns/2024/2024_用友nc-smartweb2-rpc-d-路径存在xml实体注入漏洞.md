---
title: 用友NC /smartweb2.RPC.d 路径存在XML实体注入漏洞
cve: ''
severity: 高危
type: XXE
vendor: 用友
product: 用友NC
published: '2024-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SgvDYpA9ALC70X97DUOYS2Q34gxJOopCP8iMyQLCA3bd222e8wDzJ2V0IDpDqlaiB48LbFOpkErENefPpQTwib2GdRWcL9SWYWN1ObCBvCjgnauM_xA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC_CLOUD_smartweb2.RPC.d_XML%E5%A4%96%E9%83%A8%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5.md
- https://www.cnblogs.com/pursue-security/p/17775864.html
- http://www.yxfzedu.com/article/4675
- https://cloud.tencent.com/developer/article/2416087
- https://cn-sec.com/archives/2377758.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://www.cnblogs.com/lovesaber157/p/18186678
- https://cn-sec.com/archives/2523557.html
- https://qkl.seebug.org/vuldb/ssvid-89958
---

# 用友NC /smartweb2.RPC.d 路径存在XML实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SgvDYpA9ALC70X97DUOYS2Q34gxJOopCP8iMyQLCA3bd222e8wDzJ2V0IDpDqlaiB48LbFOpkErENefPpQTwib2GdRWcL9SWYWN1ObCBvCjgnauM_xA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：用友NC
- **收录日期**：2024-01-19
- **PoC 状态**：Not yet public

## 描述

用友NC系统的HR自助存在XML外部实体注入漏洞，该漏洞利用hrѕѕ下的接口，进行ML外部实体注入

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC_CLOUD_smartweb2.RPC.d_XML%E5%A4%96%E9%83%A8%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5.md
- https://www.cnblogs.com/pursue-security/p/17775864.html
- http://www.yxfzedu.com/article/4675
- https://cloud.tencent.com/developer/article/2416087
- https://cn-sec.com/archives/2377758.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://www.cnblogs.com/lovesaber157/p/18186678
- https://cn-sec.com/archives/2523557.html
- https://qkl.seebug.org/vuldb/ssvid-89958
