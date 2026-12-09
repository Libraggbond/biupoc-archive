---
title: 圣乔ERP系统 /erp/wap/../downloadFile.action 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 圣乔ERP系统
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RPEsNyKa-CQnc3pTnxSw5bSO2JW4-NX08FjfB5lKmXci529wu9SzofAVap8s05afgBrTEE0HJtVXDorWZWfV63hpJpS0EK_CeGEdvR5kKaPMMf8HpkuQPQlst0eR
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FdownloadFile.action%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2303_77176437/article/details/144506822
- https://cn-sec.com/archives/3638342.html
- https://wiki.shikangsi.com/profile/924/
- https://cn-sec.com/archives/3564317.html
- https://www.wlaqsys.com/archives/12992
- https://github.com/Nriver/wy876-POC
---

# 圣乔ERP系统 /erp/wap/../downloadFile.action 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RPEsNyKa-CQnc3pTnxSw5bSO2JW4-NX08FjfB5lKmXci529wu9SzofAVap8s05afgBrTEE0HJtVXDorWZWfV63hpJpS0EK_CeGEdvR5kKaPMMf8HpkuQPQlst0eR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：圣乔ERP系统
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

圣乔ERP系统是一款企业资源计划管理软件，旨在帮助企业优化资源配置和提高管理效率。圣乔ERP系统的 /erp/wap/../downloadFile.action 接口存在文件读取漏洞，攻击者可以通过构造特定的请求访问服务器上的任意文件。该漏洞可能导致敏感信息泄露，例如系统配置文件、用户数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FdownloadFile.action%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2303_77176437/article/details/144506822
- https://cn-sec.com/archives/3638342.html
- https://wiki.shikangsi.com/profile/924/
- https://cn-sec.com/archives/3564317.html
- https://www.wlaqsys.com/archives/12992
- https://github.com/Nriver/wy876-POC
