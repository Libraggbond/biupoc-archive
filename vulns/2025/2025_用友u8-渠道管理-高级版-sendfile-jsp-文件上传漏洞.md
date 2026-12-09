---
title: 用友U8+渠道管理(高级版) /sendfile.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友U8
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/34S_sq24LT9veRtjRObMYQ1ha61mbTETCj0O_qzel-4wDu0ySK01wOtIUORt_kcqWKRqTMFHb7X9Kl17-BXTQzh93OEwIIvJmQWYtFUqi-PCgSqQW6ORrD1zDwM
references:
- https://mrxn.net/jswz/yonyou-u8-sendfile-upload-rce.html
- https://blog.csdn.net/misu6/article/details/150452019
- https://mrxn.net/jswz/yonyou-business-ums-sendmail-upload-rce.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
- https://blog.csdn.net/misu6/category_12921115.html
---

# 用友U8+渠道管理(高级版) /sendfile.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/34S_sq24LT9veRtjRObMYQ1ha61mbTETCj0O_qzel-4wDu0ySK01wOtIUORt_kcqWKRqTMFHb7X9Kl17-BXTQzh93OEwIIvJmQWYtFUqi-PCgSqQW6ORrD1zDwM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友U8
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

U8+渠道管理（高级版）系统中的&nbsp;sendfile.jsp&nbsp;页面存在任意文件上传漏洞。该页面未对上传文件的类型、后缀名或内容进行有效校验，攻击者可通过构造恶意请求上传包含可执行代码的文件（如&nbsp;.jsp&nbsp;WebShell），一旦上传成功并可访问，即可在服务器上执行任意命令，获取服务器控制权限，造成严重的安全风险。该漏洞可能导致敏感数据泄露、系统被植入后门或被用作跳板发起进一步攻击，建议及时修复。&nbsp;&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-u8-sendfile-upload-rce.html
- https://blog.csdn.net/misu6/article/details/150452019
- https://mrxn.net/jswz/yonyou-business-ums-sendmail-upload-rce.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
- https://blog.csdn.net/misu6/category_12921115.html
