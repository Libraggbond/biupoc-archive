---
title: TP-LINK TL-SC3171 IP Camera 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: tp-link
product: TP-LINK TL-SC3171
published: '2013-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VMZbOWpEKXbYjsYFzXrmfCJPNBVVxEyHXWbv4u126b6LbJZghjBwTjedocDkXjYk1ER3IQZxmbI8AZCEk1dlQhCy7ocu0e9XxFamY3pjdA
references:
- https://cve.imfht.com/detail/CVE-2013-2580
- https://avd.aliyun.com/detail?id=AVD-2013-2580
- https://www.51cto.com/article/449704.html
- https://cloud.tencent.com/developer/article/1035915
- https://www.exploit-db.com/exploits/27289
- https://nvd.nist.gov/vuln/detail/CVE-2013-2580
- https://github.com/advisories/GHSA-cf4f-q5h6-h25q
---

# TP-LINK TL-SC3171 IP Camera 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VMZbOWpEKXbYjsYFzXrmfCJPNBVVxEyHXWbv4u126b6LbJZghjBwTjedocDkXjYk1ER3IQZxmbI8AZCEk1dlQhCy7ocu0e9XxFamY3pjdA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：TP-LINK TL-SC3171
- **收录日期**：2013-10-12
- **PoC 状态**：Not yet public

## 描述

TP-LINK IP Cameras TL-SC3130等都是中国普联（TP-LINK）公司的网络摄像机产品。 TP-LINK IP Cameras LM.1.6.18P12_sign6之前的版本中的cgi-bin/uploadfile文件中存在未限制文件上传漏洞，远程攻击者可通过发送直接请求到mnt/mtd目录下的文件利用该漏洞上传任意文件。以下型号受到影响：TP-LINK IP Cameras TL-SC3130，TL-SC3130G，TL-SC3171，TL-SC3171G。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2013-2580
- https://avd.aliyun.com/detail?id=AVD-2013-2580
- https://www.51cto.com/article/449704.html
- https://cloud.tencent.com/developer/article/1035915
- https://www.exploit-db.com/exploits/27289
- https://nvd.nist.gov/vuln/detail/CVE-2013-2580
- https://github.com/advisories/GHSA-cf4f-q5h6-h25q
