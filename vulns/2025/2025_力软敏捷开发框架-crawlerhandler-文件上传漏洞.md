---
title: 力软敏捷开发框架 CrawlerHandler 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: 力软敏捷开发框架
published: '2025-05-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iSM18F21jaUhnZreEaoZlZDBx-moz73vNk4rxRf18UYWJgYDD0pAG-pIII0Rcee2WEEFoCYNapxC4kOT2YSMIWjEDNYgwO7ZVUpvJBXVzdToNp4x_g
references:
- https://cn-sec.com/archives/4088434.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-04558
- https://avd.aliyun.com/detail?id=AVD-2021-896193
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://stack.chaitin.com/vuldb/detail/e7711905-fe41-4703-b7ae-8db6992a3932
- https://www.ddpoc.com/DVB-2022-3610.html
- https://zone.ci/aliyun/ali_nonvd/247704.html
- https://www.gm7.org/archives/32778
- https://www.gm7.org/archives/51542
---

# 力软敏捷开发框架 CrawlerHandler 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iSM18F21jaUhnZreEaoZlZDBx-moz73vNk4rxRf18UYWJgYDD0pAG-pIII0Rcee2WEEFoCYNapxC4kOT2YSMIWjEDNYgwO7ZVUpvJBXVzdToNp4x_g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：力软敏捷开发框架
- **收录日期**：2025-05-20
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。力软敏捷开发框架 ueditor组件存在文件上传漏洞，可远程下载恶意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4088434.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-04558
- https://avd.aliyun.com/detail?id=AVD-2021-896193
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://stack.chaitin.com/vuldb/detail/e7711905-fe41-4703-b7ae-8db6992a3932
- https://www.ddpoc.com/DVB-2022-3610.html
- https://zone.ci/aliyun/ali_nonvd/247704.html
- https://www.gm7.org/archives/32778
- https://www.gm7.org/archives/51542
