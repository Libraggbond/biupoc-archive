---
title: Walrus_Digit WalRack文件扩展处理任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: WalrusDigit WalRack
published: '2011-06-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nDeSUX_ZP7qyFVKx9wQ7-kjcgyg2tMDwmQMQRLL_nMWeKfy1y644n1nCdre5-p98YIUmFSfxOHixrfxr49uLR4YhBU7mjz2jhQmW-p19D4ERITRCpA
references:
- https://zone.ci/aliyun/ali_nvd/214196.html
- https://cve.imfht.com/detail/CVE-2011-1329
- https://jvn.jp/en/jp/JVN46984044/index.html
- https://avd.aliyun.com/detail?id=AVD-2011-2215
- https://www.vulmon.com/searchpage?q=Walrus%20Digit%20Walrack%202.0.4
- https://opencve.ameos.net/cve/?vendor=walrus_digit&product=walrack
---

# Walrus_Digit WalRack文件扩展处理任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nDeSUX_ZP7qyFVKx9wQ7-kjcgyg2tMDwmQMQRLL_nMWeKfy1y644n1nCdre5-p98YIUmFSfxOHixrfxr49uLR4YhBU7mjz2jhQmW-p19D4ERITRCpA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WalrusDigit WalRack
- **收录日期**：2011-06-01
- **PoC 状态**：Not yet public

## 描述

WalRack 1.1.8，2.0.6及其他版本中存在任意文件上传漏洞。由于文件扩展处理没有正确验证用户提供的输入导致产生此漏洞，攻击者可以借助与双重扩展有关的向量，上传任意文件到受影响的计算机，导致执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/214196.html
- https://cve.imfht.com/detail/CVE-2011-1329
- https://jvn.jp/en/jp/JVN46984044/index.html
- https://avd.aliyun.com/detail?id=AVD-2011-2215
- https://www.vulmon.com/searchpage?q=Walrus%20Digit%20Walrack%202.0.4
- https://opencve.ameos.net/cve/?vendor=walrus_digit&product=walrack
