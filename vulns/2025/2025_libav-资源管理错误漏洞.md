---
title: libav 资源管理错误漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: libav
published: '2025-08-07 15:34:26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MzmD08X7_zKiFodeHkulY7ieln9A_090AubBtjY3TYWuP4TZhWJfmQIK2AlKCyF98MEBAoolAAfy
references:
- https://cve.imfht.com/detail/CVE-2025-8585
- https://www.knowsafe.com/ti/info/0/999336
- https://cve.imfht.com/detail/CVE-2019-14442
- https://cve.imfht.com/detail/CVE-2019-14372
- https://avd.aliyun.com/product?prod=libav
- https://nvd.nist.gov/vuln/detail/CVE-2025-8584
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-94923
---

# libav 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MzmD08X7_zKiFodeHkulY7ieln9A_090AubBtjY3TYWuP4TZhWJfmQIK2AlKCyF98MEBAoolAAfy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：libav
- **收录日期**：2025-08-07 15:34:26
- **PoC 状态**：Not yet public

## 描述

Libav是Libav团队的一套跨平台的可对音频和视频进行录制、转换的解决方案，它包含了一个libavcodec编码器。 libav 12.3及之前版本存在资源管理错误漏洞，该漏洞源于组件DSS File Demuxer中文件/avtools/avconv.c的函数main存在双重释放。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-8585
- https://www.knowsafe.com/ti/info/0/999336
- https://cve.imfht.com/detail/CVE-2019-14442
- https://cve.imfht.com/detail/CVE-2019-14372
- https://avd.aliyun.com/product?prod=libav
- https://nvd.nist.gov/vuln/detail/CVE-2025-8584
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-94923
