---
title: 华天-OA /OAapp/jsp/trace/ntkouploadsign.jsp 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 华天
published: '2025-02-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XgjQYnabWSW3CsRiArpkHYoLY7ZBnRdJCNPmIHxylJBrnkfSrXVo7zKHC8QEyCGR9EOs5klx_GbX8AyCXMBFcGQtTGy4G7CbKQfz6CkHzwL_fGmfh_Br-APCRW7NJBA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9B/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9BOA%E7%B3%BB%E7%BB%9Fupload.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/pocwiki/blob/main/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9BOA%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/8145a12f-d02f-4689-92de-999634b6ed1b
- https://bbs.decoyit.com/thread-207-1-1.html
- https://www.ddpoc.com/poc/DVB-2022-3804.html
- https://github.com/MY0723/2022-Hvv-POC/blob/main/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9B%20OA%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1261706.html
- https://blog.csdn.net/qq_53733257/article/details/135123187
- https://avd.aliyun.com/detail?id=AVD-2022-1391593
---

# 华天-OA /OAapp/jsp/trace/ntkouploadsign.jsp 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XgjQYnabWSW3CsRiArpkHYoLY7ZBnRdJCNPmIHxylJBrnkfSrXVo7zKHC8QEyCGR9EOs5klx_GbX8AyCXMBFcGQtTGy4G7CbKQfz6CkHzwL_fGmfh_Br-APCRW7NJBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：华天
- **收录日期**：2025-02-11
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9B/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9BOA%E7%B3%BB%E7%BB%9Fupload.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/pocwiki/blob/main/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9BOA%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/8145a12f-d02f-4689-92de-999634b6ed1b
- https://bbs.decoyit.com/thread-207-1-1.html
- https://www.ddpoc.com/poc/DVB-2022-3804.html
- https://github.com/MY0723/2022-Hvv-POC/blob/main/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9B%20OA%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1261706.html
- https://blog.csdn.net/qq_53733257/article/details/135123187
- https://avd.aliyun.com/detail?id=AVD-2022-1391593
