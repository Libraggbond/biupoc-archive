---
title: Silicon Graphics LibTIFF 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Silicon Graphics LibTIFF
published: '2016-10-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8h09mpGZYLguhEbIwjd1quOykAUnF43QyN0k5-sl-W8nFp4DvLnlaqmnig6fFN9t3XCBjYUc_o1mJxK7BoaA72LQC7Ov3sRgwFedEA
references:
- https://www.cnvd.org.cn/patchInfo/show/83338
- https://avd.aliyun.com/detail?id=AVD-2022-0891
- https://avd.aliyun.com/detail?id=AVD-2022-0865
- https://security.zone.ci/aliyun/ali_highrisk/12404.html
- https://www.oscs1024.com/hd/MPS-2016-5515
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-00978
- https://blog.talosintelligence.com/libtiff-code-execution/
- https://nvd.nist.gov/vuln/detail/cve-2016-8331
- https://blogs.cisco.com/security/talos/libtiff-code-execution
- https://threatpost.com/remote-code-execution-vulnerabilities-plague-libtiff-library/121570/
- https://www.zdnet.com/article/libtiff-library-security-flaws-lead-to-remote-code-execution/
---

# Silicon Graphics LibTIFF 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8h09mpGZYLguhEbIwjd1quOykAUnF43QyN0k5-sl-W8nFp4DvLnlaqmnig6fFN9t3XCBjYUc_o1mJxK7BoaA72LQC7Ov3sRgwFedEA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Silicon Graphics LibTIFF
- **收录日期**：2016-10-29
- **PoC 状态**：Not yet public

## 描述

Silicon Graphics LibTIFF是美国Silicon Graphics公司的一个读写TIFF（标签图像文件格式）文件的库。该库包含一些处理TIFF文件的命令行工具。 Silicon Graphics LibTIFF 4.0.6版本中的TIFF图像处理存在远程代码执行漏洞。攻击者可借助特制的TIFF文档利用该漏洞执行远程代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/patchInfo/show/83338
- https://avd.aliyun.com/detail?id=AVD-2022-0891
- https://avd.aliyun.com/detail?id=AVD-2022-0865
- https://security.zone.ci/aliyun/ali_highrisk/12404.html
- https://www.oscs1024.com/hd/MPS-2016-5515
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-00978
- https://blog.talosintelligence.com/libtiff-code-execution/
- https://nvd.nist.gov/vuln/detail/cve-2016-8331
- https://blogs.cisco.com/security/talos/libtiff-code-execution
- https://threatpost.com/remote-code-execution-vulnerabilities-plague-libtiff-library/121570/
- https://www.zdnet.com/article/libtiff-library-security-flaws-lead-to-remote-code-execution/
