---
title: Tenda W30E VirtualSer 栈溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: W30E VirtualSer
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Eq6eAoveRFg_wJi1RO0gRsudbe-X_q8PL5Wj6_OS2avueMNNEOgqueNenvDxLPs6JI5mKIXbRDNqoWjJt1w
references:
- https://github.com/z1r00/IOT_Vul/blob/main/Tenda/W30E/VirtualSer/readme.md
- https://cvefeed.io/vuln/detail/CVE-2022-45517
- https://access.redhat.com/security/cve/cve-2022-45517
- https://avd.aliyun.com/detail?id=AVD-2022-45514
- https://www.cnvd.org.cn/patchInfo/show/415601
- https://xjzx.ccit.edu.cn/info/1013/2370.htm
- https://www.sxxdckj.com/cms/a/Tenda-W30E-zhan-huan-chong-qu-yi-chu-lou-dong.html
- https://sxxdckj.com/cms/a/Tenda-W30E-formSetCfm-han-shu-zhan-huan-chong-qu-yi-chu-lou-dong.html
- https://avd.aliyun.com/detail?id=AVD-2022-45506
- https://avd.aliyun.com/detail?id=AVD-2022-45507
- https://avd.aliyun.com/detail?id=AVD-2022-45519
- https://avd.aliyun.com/detail?id=AVD-2023-49405
- https://vuldb.com/vuln/215159
- https://cve.yack.one/cve/CVE-2022-45517
- https://isomer-user-content.by.gov.sg/36/f01c0546-99a2-445c-9c4e-6a8cba579aaf/14-December-2022.pdf
- https://hisecure.hinet.net/secureinfo/popup.php?cert_id=HiNet-2022-0137
- https://app.opencve.io/cve/?vendor=tenda&product=w3&page=2
- https://stack.watch/product/tenda/
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-11735
- https://avd.aliyun.com/detail?id=AVD-2022-45517
---

# Tenda W30E VirtualSer 栈溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Eq6eAoveRFg_wJi1RO0gRsudbe-X_q8PL5Wj6_OS2avueMNNEOgqueNenvDxLPs6JI5mKIXbRDNqoWjJt1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：W30E VirtualSer
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

Tenda W30E存在栈溢出漏洞，该漏洞是由于VirtualSer接口对用户的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/z1r00/IOT_Vul/blob/main/Tenda/W30E/VirtualSer/readme.md
- https://cvefeed.io/vuln/detail/CVE-2022-45517
- https://access.redhat.com/security/cve/cve-2022-45517
- https://avd.aliyun.com/detail?id=AVD-2022-45514
- https://www.cnvd.org.cn/patchInfo/show/415601
- https://xjzx.ccit.edu.cn/info/1013/2370.htm
- https://www.sxxdckj.com/cms/a/Tenda-W30E-zhan-huan-chong-qu-yi-chu-lou-dong.html
- https://sxxdckj.com/cms/a/Tenda-W30E-formSetCfm-han-shu-zhan-huan-chong-qu-yi-chu-lou-dong.html
- https://avd.aliyun.com/detail?id=AVD-2022-45506
- https://avd.aliyun.com/detail?id=AVD-2022-45507
- https://avd.aliyun.com/detail?id=AVD-2022-45519
- https://avd.aliyun.com/detail?id=AVD-2023-49405
- https://vuldb.com/vuln/215159
- https://cve.yack.one/cve/CVE-2022-45517
- https://isomer-user-content.by.gov.sg/36/f01c0546-99a2-445c-9c4e-6a8cba579aaf/14-December-2022.pdf
- https://hisecure.hinet.net/secureinfo/popup.php?cert_id=HiNet-2022-0137
- https://app.opencve.io/cve/?vendor=tenda&product=w3&page=2
- https://stack.watch/product/tenda/
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-11735
- https://avd.aliyun.com/detail?id=AVD-2022-45517
