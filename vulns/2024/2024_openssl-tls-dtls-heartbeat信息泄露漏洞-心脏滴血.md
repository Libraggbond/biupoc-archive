---
title: OpenSSL TLS/DTLS Heartbeat信息泄露漏洞（心脏滴血）
cve: ''
severity: 中危
type: Info-Disclosure
vendor: ''
product: ssl
published: '2024-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TWXSdYW0xqPYmd9zlPFAuW5q0Yn6HQotjEDpAqcwjZB5VLlORVqlFZqIihxgaX-Y7vfQ6tF8WmEfoTk8rc4-SHU8ohGmSZ-eDyKWNA_xQrchf8afQ2kx7-I
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/Cisco-SA-20140408-CVE-2014-0160
- https://datacentersupport.lenovo.com/is/zh/solutions/ht100823
- https://blog.nsfocus.net/openssl-bleed/
- https://www.heartbleed.com/
- https://wuu.wikipedia.org/wiki/%E5%BF%83%E8%84%8F%E5%87%BA%E8%A1%80%E6%BC%8F%E6%B4%9E
- https://www.antiy.com/response/heartbleed_faq.html
- https://blog.trendmicro.com.tw/?p=7904
- https://exexute.github.io/2019/03/05/cve-2014-0160-%E5%BF%83%E8%84%8F%E6%BB%B4%E8%A1%80%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://www.nics.nat.gov.tw/core_business/information_security_information_sharing/Critical_Vulnerability_Information/Heartbleed/
- https://zh.wikipedia.org/zh-cn/%E5%BF%83%E8%84%8F%E5%87%BA%E8%A1%80%E6%BC%8F%E6%B4%9E
- https://www.cnblogs.com/Sylon/p/11747448.html
- https://blog.csdn.net/seanyang_/article/details/134052968
- https://stack.chaitin.com/vuldb/detail/c7ddf30d-d666-4675-9a17-3c35c1f85213
- https://zhuanlan.zhihu.com/p/589872089
- https://www.edu.cn/xxh/fei/zxz/201503/t20150305_1235271.shtml
- https://comate.baidu.com/zh/page/0cy2mvemaj7
- https://bbs.sangfor.com.cn/forum.php?mod=viewthread&tid=289163
---

# OpenSSL TLS/DTLS Heartbeat信息泄露漏洞（心脏滴血）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TWXSdYW0xqPYmd9zlPFAuW5q0Yn6HQotjEDpAqcwjZB5VLlORVqlFZqIihxgaX-Y7vfQ6tF8WmEfoTk8rc4-SHU8ohGmSZ-eDyKWNA_xQrchf8afQ2kx7-I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：ssl
- **收录日期**：2024-05-09
- **PoC 状态**：Not yet public

## 描述

OpenSSL中存在信息泄露漏洞，又称“心脏滴血”。此漏洞是由于处理TLS/DTLS心跳包时出现错误导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/Cisco-SA-20140408-CVE-2014-0160
- https://datacentersupport.lenovo.com/is/zh/solutions/ht100823
- https://blog.nsfocus.net/openssl-bleed/
- https://www.heartbleed.com/
- https://wuu.wikipedia.org/wiki/%E5%BF%83%E8%84%8F%E5%87%BA%E8%A1%80%E6%BC%8F%E6%B4%9E
- https://www.antiy.com/response/heartbleed_faq.html
- https://blog.trendmicro.com.tw/?p=7904
- https://exexute.github.io/2019/03/05/cve-2014-0160-%E5%BF%83%E8%84%8F%E6%BB%B4%E8%A1%80%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://www.nics.nat.gov.tw/core_business/information_security_information_sharing/Critical_Vulnerability_Information/Heartbleed/
- https://zh.wikipedia.org/zh-cn/%E5%BF%83%E8%84%8F%E5%87%BA%E8%A1%80%E6%BC%8F%E6%B4%9E
- https://www.cnblogs.com/Sylon/p/11747448.html
- https://blog.csdn.net/seanyang_/article/details/134052968
- https://stack.chaitin.com/vuldb/detail/c7ddf30d-d666-4675-9a17-3c35c1f85213
- https://zhuanlan.zhihu.com/p/589872089
- https://www.edu.cn/xxh/fei/zxz/201503/t20150305_1235271.shtml
- https://comate.baidu.com/zh/page/0cy2mvemaj7
- https://bbs.sangfor.com.cn/forum.php?mod=viewthread&tid=289163
