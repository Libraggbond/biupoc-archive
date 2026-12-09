---
title: 泛微e-office /webservice/upload.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,AI,两高一弱
vendor: 泛微
product: 泛微e_office
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VeReeISaizPaBpgjV5XaAzTE6IW0uH4FsPSOmmqB1Q6FAl7zIaIexWQNp4ScTM7N30oYT5IlXaqV3ppw9487S9DQ1pNof5mlgwaM1vEgWo7O
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE-eoffice-webservice-file-upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/eoffice-webservice-upload-rce.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-06655
- https://qkl.seebug.org/vuldb/ssvid-90462
- https://cn-sec.com/archives/1952621.html
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0125592
- https://avd.aliyun.com/detail?id=AVD-2021-914249
---

# 泛微e-office /webservice/upload.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VeReeISaizPaBpgjV5XaAzTE6IW0uH4FsPSOmmqB1Q6FAl7zIaIexWQNp4ScTM7N30oYT5IlXaqV3ppw9487S9DQ1pNof5mlgwaM1vEgWo7O) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,AI,两高一弱
- **影响产品**：泛微e_office
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

泛微E-Office是一款标准化的协同OA办公软件，旨在为企业提供移动化、无纸化、数字化的办公平台。该漏洞存在于泛微e-office的文件上传功能中，攻击者可以通过上传特制的PHP文件，执行恶意代码，实现服务器的远程控制，进而可能造成敏感信息泄露、数据篡改等危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE-eoffice-webservice-file-upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/eoffice-webservice-upload-rce.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-06655
- https://qkl.seebug.org/vuldb/ssvid-90462
- https://cn-sec.com/archives/1952621.html
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0125592
- https://avd.aliyun.com/detail?id=AVD-2021-914249
