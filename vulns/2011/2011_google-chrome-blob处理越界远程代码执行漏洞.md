---
title: Google Chrome Blob处理越界远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: ''
product: Google Chrome
published: '2011-05-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/11wD29hTV158nAZF1Mk-Zve59jBhMcMw1pBCmTcGQQPr77TF3HECCrQBZaXj4lzZhedcVLk4bS2CCPgNH3NMelIr6O-8MTtLz1xK3UXE9glh
references:
- https://cve.imfht.com/detail/CVE-2011-1807
- https://zone.ci/aliyun/ali_nvd/214213.html
- https://www.nsfocus.net/vulndb/16869
- https://www.linuxidc.com/Linux/2011-05/36681.htm
- https://www.cnvd.org.cn/webinfo/show/2450
---

# Google Chrome Blob处理越界远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/11wD29hTV158nAZF1Mk-Zve59jBhMcMw1pBCmTcGQQPr77TF3HECCrQBZaXj4lzZhedcVLk4bS2CCPgNH3NMelIr6O-8MTtLz1xK3UXE9glh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Google Chrome
- **收录日期**：2011-05-27
- **PoC 状态**：Not yet public

## 描述

Google Chrome是美国谷歌（Google）公司开发的一款Web浏览器。Google Chrome 11.0.696.71之前版本不能正确处理超大的二进制数据块。远程攻击者可以通过引诱可信用户查看恶意网页，触发越界访问，在应用程序上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2011-1807
- https://zone.ci/aliyun/ali_nvd/214213.html
- https://www.nsfocus.net/vulndb/16869
- https://www.linuxidc.com/Linux/2011-05/36681.htm
- https://www.cnvd.org.cn/webinfo/show/2450
