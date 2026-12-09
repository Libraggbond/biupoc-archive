---
title: 深信服运维安全管理系统 /fort/system/safeCert;help/upload_safe_cert 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 深信服
product: 深信服运维安全管理系统
published: '2026-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gAtY_7eKKGPCNM5rfrwbXTkaK3Dy84ISAKMMV7W0RobfOR1zrFwlZrZXH2S2d-5nA30sH_KdXqa4ZARnYXmvC7u4WQuOyaxtAE2igDRe6fBSrJoo45NGTKNmEOw9-BR6BwwwGUMnv4kxguSnpBH826tpCvq_cT14pRsN
references:
- https://cn-sec.com/archives/5076960.html
- https://www.secrss.com/articles/85117
- https://mp.weixin.qq.com/s/7dDD6FJ5GYWKWzr_XowZJQ
- https://github.com/master-abc/cve/issues/10
- https://cn-sec.com/archives/4700200.html
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- http://zone.ci/secarticles/wx/561432.html
- https://zone.ci/secarticles/wx/504097.html
- https://www.freebuf.com/articles/vuls/458971.html
- https://cve.imfht.com/detail/CVE-2025-12916?lang=en
- https://www.ctfiot.com/282760.html
- https://cn-sec.com/archives/4902891.html
- http://zone.ci/secarticles/wx/552973.html
- https://sec.ha.edu.cn/front/LoopholeDetail.aspx?id=88
- https://www.oscs1024.com/hd/MPS-yjfa-d5n7
- http://zone.ci/secarticles/wx/497699.html
- https://www.szai.edu.cn/xxhglzx/info/1172/3709.htm
- https://www.sangfor.com.cn/sec_center/bulletins
- https://cn-sec.com/archives/4691994.html
- https://zone.ci/secarticles/wx/490328.html
---

# 深信服运维安全管理系统 /fort/system/safeCert;help/upload_safe_cert 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gAtY_7eKKGPCNM5rfrwbXTkaK3Dy84ISAKMMV7W0RobfOR1zrFwlZrZXH2S2d-5nA30sH_KdXqa4ZARnYXmvC7u4WQuOyaxtAE2igDRe6fBSrJoo45NGTKNmEOw9-BR6BwwwGUMnv4kxguSnpBH826tpCvq_cT14pRsN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：深信服运维安全管理系统
- **收录日期**：2026-08-07
- **PoC 状态**：Not yet public

## 描述

SANGFOR-运维安全管理系统是深信服推出的运维安全与堡垒机类管理平台，提供账号管理、运维审计、访问控制、证书管理等功能，常用于企业内网关键系统和服务器的集中运维管控。SANGFOR-运维安全管理系统 /fort/system/safeCert;help/upload_safe_cert 接口存在命令执行漏洞，攻击者可在未授权的情况下执行系统命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5076960.html
- https://www.secrss.com/articles/85117
- https://mp.weixin.qq.com/s/7dDD6FJ5GYWKWzr_XowZJQ
- https://github.com/master-abc/cve/issues/10
- https://cn-sec.com/archives/4700200.html
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- http://zone.ci/secarticles/wx/561432.html
- https://zone.ci/secarticles/wx/504097.html
- https://www.freebuf.com/articles/vuls/458971.html
- https://cve.imfht.com/detail/CVE-2025-12916?lang=en
- https://www.ctfiot.com/282760.html
- https://cn-sec.com/archives/4902891.html
- http://zone.ci/secarticles/wx/552973.html
- https://sec.ha.edu.cn/front/LoopholeDetail.aspx?id=88
- https://www.oscs1024.com/hd/MPS-yjfa-d5n7
- http://zone.ci/secarticles/wx/497699.html
- https://www.szai.edu.cn/xxhglzx/info/1172/3709.htm
- https://www.sangfor.com.cn/sec_center/bulletins
- https://cn-sec.com/archives/4691994.html
- https://zone.ci/secarticles/wx/490328.html
