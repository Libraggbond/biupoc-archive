---
title: 用友NC Cloud /portal/pt/file/upload 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友NC
published: '2024-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EIxlsKhzY8zS5V2mrnKT377NhaJxX4YJL01DEKSp8YbZLKT1wfIELdbj7pnNwkS7d3X-m39kEMHvyCcgxTIM3BcVdIIrFsgEqtyy2QMlNtl9Pq2n2Sq-odg
references:
- https://www.secevery.com/toBugInfo?id=1862080217227247617
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FFileManager%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3135973.html
- https://starmap.dbappsecurity.com.cn/info/6974
- https://blog.csdn.net/m0_73334898/article/details/139041413
- https://www.zbysec.com/?mod=news_detail&id=112
- https://mrxn.net/jswz/yonyou-ncc-LfwFileUploadServlet-rce.html
---

# 用友NC Cloud /portal/pt/file/upload 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EIxlsKhzY8zS5V2mrnKT377NhaJxX4YJL01DEKSp8YbZLKT1wfIELdbj7pnNwkS7d3X-m39kEMHvyCcgxTIM3BcVdIIrFsgEqtyy2QMlNtl9Pq2n2Sq-odg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友NC
- **收录日期**：2024-11-28
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1862080217227247617
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FFileManager%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3135973.html
- https://starmap.dbappsecurity.com.cn/info/6974
- https://blog.csdn.net/m0_73334898/article/details/139041413
- https://www.zbysec.com/?mod=news_detail&id=112
- https://mrxn.net/jswz/yonyou-ncc-LfwFileUploadServlet-rce.html
