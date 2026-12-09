---
title: 汉王e脸通综合管理平台 /manage/personnel/fileDownload.do 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2025
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qA9ZYnQa-iGXLmexMMuAuGwLgPX2X7Gb8HLNkBNd0ZiQLv1wlpkOyA1JhpDoLDuFhYFZJnlfE_aFW0UMYE9bdS0TpoQjkGJbeWlEgk7qUKsEEMrL2dEvOn2zgFC9budtZZ2WBWWy5pdxt9PesrW4
references:
- https://mrxn.net/jswz/hanvon-efacego-personnel-fileDownload-fileread.html
- https://cn-sec.com/archives/4148222.html
- https://github.com/Stone-One-1/HanWang-Arbitrary-file-reading-poc
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/4132103.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 汉王e脸通综合管理平台 /manage/personnel/fileDownload.do 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qA9ZYnQa-iGXLmexMMuAuGwLgPX2X7Gb8HLNkBNd0ZiQLv1wlpkOyA1JhpDoLDuFhYFZJnlfE_aFW0UMYE9bdS0TpoQjkGJbeWlEgk7qUKsEEMrL2dEvOn2zgFC9budtZZ2WBWWy5pdxt9PesrW4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-16
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款用于智慧园区管理的综合性平台，提供人员管理、设备管理等功能。该平台的 /manage/personnel/fileDownload.do 接口存在任意文件读取漏洞，攻击者可以通过构造恶意请求读取系统中的敏感文件，可能导致信息泄露和安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-personnel-fileDownload-fileread.html
- https://cn-sec.com/archives/4148222.html
- https://github.com/Stone-One-1/HanWang-Arbitrary-file-reading-poc
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/4132103.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
