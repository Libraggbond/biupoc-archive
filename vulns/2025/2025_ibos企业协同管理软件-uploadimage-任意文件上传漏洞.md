---
title: IBOS企业协同管理软件 uploadimage 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: IBOS企业协同管理软件
published: '2025-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-NlknFz6EvL_Gn1WUEeN2qDcBBiDL8KkOlAbNoKdI9crKb7msMF-TqUE8NSpsnDZkdKWZ1aOHRH4RxZJ5TIsdwVQRgUcn76CGRPa7Q_sW1PZE-1vE1NhPjLAKOk
references:
- https://www.secevery.com/toBugInfo?id=1895386047380766722
- https://qkl.seebug.org/vuldb/ssvid-96403
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/IBOS-%E6%95%B0%E6%8D%AE%E5%BA%93%E6%A8%A1%E5%9D%97-%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www1.szu.edu.cn/nc/view.asp?id=567
- https://qkl.seebug.org/category/upload-files?page=6
---

# IBOS企业协同管理软件 uploadimage 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-NlknFz6EvL_Gn1WUEeN2qDcBBiDL8KkOlAbNoKdI9crKb7msMF-TqUE8NSpsnDZkdKWZ1aOHRH4RxZJ5TIsdwVQRgUcn76CGRPa7Q_sW1PZE-1vE1NhPjLAKOk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：IBOS企业协同管理软件
- **收录日期**：2025-02-28
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1895386047380766722
- https://qkl.seebug.org/vuldb/ssvid-96403
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/IBOS-%E6%95%B0%E6%8D%AE%E5%BA%93%E6%A8%A1%E5%9D%97-%E5%90%8E%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www1.szu.edu.cn/nc/view.asp?id=567
- https://qkl.seebug.org/category/upload-files?page=6
