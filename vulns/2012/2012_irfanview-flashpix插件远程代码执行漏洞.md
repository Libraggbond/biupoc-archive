---
title: IrfanView FlashPix插件远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: IrfanView
published: '2012-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NLoUDwB1fzq1wYMQoERtnLirIo5k-HruJiCMnMJISM7gYbfQv4k_l1D_duVwuUQs5vEBXtvbDHSj4GACZe2hzRtEpoNm5cB2xnd3
references:
- https://jc.chazidian.com/mip/news173415/
- https://www.hkcert.org/tc/security-bulletin/irfanview-flashpix-plugin-fpx-processing-integer-overflow-vulnerability
- https://www.linuxidc.com/Linux/2012-04/58775.htm
- https://app.opencve.io/cve/?vendor=irfanview
- https://exchange.xforce.ibmcloud.com/vulnerabilities/84903
- https://www.hkcert.org/security-bulletin/irfanview-flashpix-plugin-fpx-processing-integer-overflow-vulnerability
- https://www.exploit-db.com/exploits/18256
- https://cve.imfht.com/product/IrfanView%20FlashPix%20PlugIn?lang=en
- https://vulmon.com/searchpage?q=Irfanview%20Flashpix%20Plugin%204.32
- https://www.tenable.com/plugins/nessus/68888
- https://nvd.nist.gov/vuln/detail/CVE-2013-3486
- https://access.redhat.com/security/cve/cve-2013-3486
---

# IrfanView FlashPix插件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NLoUDwB1fzq1wYMQoERtnLirIo5k-HruJiCMnMJISM7gYbfQv4k_l1D_duVwuUQs5vEBXtvbDHSj4GACZe2hzRtEpoNm5cB2xnd3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：IrfanView
- **收录日期**：2012-11-03
- **PoC 状态**：Not yet public

## 描述

IrfanView是波黑软件开发者Irfan Skiljan所研发的一款图片浏览器，它支持图片浏览、图片编辑、图片格式转换等。IrfanView中使用FlashPix插件4.2.2.0版本中的libfpx 1.3.1-1之前版本中的jpeg/dectile.c中的‘Free_All_Memory’函数中存在双重释放漏洞。远程攻击者利用该漏洞通过特制的FPX图像导致拒绝服务（崩溃）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://jc.chazidian.com/mip/news173415/
- https://www.hkcert.org/tc/security-bulletin/irfanview-flashpix-plugin-fpx-processing-integer-overflow-vulnerability
- https://www.linuxidc.com/Linux/2012-04/58775.htm
- https://app.opencve.io/cve/?vendor=irfanview
- https://exchange.xforce.ibmcloud.com/vulnerabilities/84903
- https://www.hkcert.org/security-bulletin/irfanview-flashpix-plugin-fpx-processing-integer-overflow-vulnerability
- https://www.exploit-db.com/exploits/18256
- https://cve.imfht.com/product/IrfanView%20FlashPix%20PlugIn?lang=en
- https://vulmon.com/searchpage?q=Irfanview%20Flashpix%20Plugin%204.32
- https://www.tenable.com/plugins/nessus/68888
- https://nvd.nist.gov/vuln/detail/CVE-2013-3486
- https://access.redhat.com/security/cve/cve-2013-3486
