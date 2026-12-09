---
title: Smartbi extensions 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: smartbi
product: Smartbi
published: '2025-03-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/POumXwl0o2j55mkbonloYtV-feT1JXhQLGV3ZY14Xwe-FXwiB-oe8XuZuJTNUSCzKWWjgGUDmI5DQbrK1KLdh7Y2VjJlJQ
references:
- https://www.secevery.com/toBugInfo?id=1899002374741868545
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/SmartBi/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.venustech.com.cn/new_type/aqtg/20191212/18245.html
- https://www.smartbi.com.cn/patchinfo
- https://github.com/Threekiii/Awesome-POC
- https://blog.csdn.net/qq_53003652/article/details/135069768
- https://www.cnblogs.com/haidragon/p/16851987.html
- https://juejin.cn/post/7272196864510132281
- https://cve.imfht.com/detail/CVE-2023-7305
- https://github.com/advisories/GHSA-75gf-3x5v-8fcm
---

# Smartbi extensions 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/POumXwl0o2j55mkbonloYtV-feT1JXhQLGV3ZY14Xwe-FXwiB-oe8XuZuJTNUSCzKWWjgGUDmI5DQbrK1KLdh7Y2VjJlJQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：Smartbi
- **收录日期**：2025-03-10
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1899002374741868545
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/SmartBi/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.venustech.com.cn/new_type/aqtg/20191212/18245.html
- https://www.smartbi.com.cn/patchinfo
- https://github.com/Threekiii/Awesome-POC
- https://blog.csdn.net/qq_53003652/article/details/135069768
- https://www.cnblogs.com/haidragon/p/16851987.html
- https://juejin.cn/post/7272196864510132281
- https://cve.imfht.com/detail/CVE-2023-7305
- https://github.com/advisories/GHSA-75gf-3x5v-8fcm
