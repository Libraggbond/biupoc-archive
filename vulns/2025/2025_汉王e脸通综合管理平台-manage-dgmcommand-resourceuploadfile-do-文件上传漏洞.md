---
title: 汉王e脸通综合管理平台 /manage/dgmCommand/resourceUploadFile.do 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2025
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vUFYbxCRlEXicXu5ONlbhq0JQgM6EkRPFKghICaEYRb6USOnhfns3OX7kgz3KImsZ2GDo7oORYXrGgNelyObBCW89gkHLeRil9p2Pqz2JdrajcqyeK_Evb0DZeas2mkbjSt77x2Ohw6jII2L1SK5SRp-__gsgA
references:
- https://mrxn.net/jswz/hanvon-efacego-dgmCommand-resourceUploadFile-rce.html
- https://nosec.org/m/share/5888.html
- https://cn-sec.com/archives/4450958.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://cn-sec.com/archives/4132103.html
- https://www.gm7.org/archives/95023
- https://cn-sec.com/archives/4324371.html
- https://cn-sec.com/archives/4313998.html
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 汉王e脸通综合管理平台 /manage/dgmCommand/resourceUploadFile.do 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vUFYbxCRlEXicXu5ONlbhq0JQgM6EkRPFKghICaEYRb6USOnhfns3OX7kgz3KImsZ2GDo7oORYXrGgNelyObBCW89gkHLeRil9p2Pqz2JdrajcqyeK_Evb0DZeas2mkbjSt77x2Ohw6jII2L1SK5SRp-__gsgA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2025
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-03
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款用于智慧园区管理的综合性平台，提供多种功能模块以满足园区管理需求。该平台的 /manage/dgmCommand/resourceUploadFile.do 接口存在文件上传漏洞，攻击者可以利用该漏洞上传恶意文件，从而控制服务器或执行任意代码，导致系统安全性受到严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-dgmCommand-resourceUploadFile-rce.html
- https://nosec.org/m/share/5888.html
- https://cn-sec.com/archives/4450958.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://cn-sec.com/archives/4132103.html
- https://www.gm7.org/archives/95023
- https://cn-sec.com/archives/4324371.html
- https://cn-sec.com/archives/4313998.html
- https://github.com/Mr-xn/Penetration_Testing_POC
