---
title: 圣乔ERP系统 /erp/wap/../uploadFile.action 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 圣乔ERP系统
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VHsEzlmcz0XGPp7wnAiqSXMXkYn01AoWYp7xQ_OWRiGoMfFvEbo7K9IHccKRiRwJAHzrMsTJ9669zRdCNnJDFJ-c29wUDLujuqsN1lx7hOvnyoCw780KAAMiHw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FuploadFile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FdownloadFile.action%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/3638342.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9Flogin.action%E5%AD%98%E5%9C%A8Struts2%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2303_77176437/article/details/144506822
---

# 圣乔ERP系统 /erp/wap/../uploadFile.action 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VHsEzlmcz0XGPp7wnAiqSXMXkYn01AoWYp7xQ_OWRiGoMfFvEbo7K9IHccKRiRwJAHzrMsTJ9669zRdCNnJDFJ-c29wUDLujuqsN1lx7hOvnyoCw780KAAMiHw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：圣乔ERP系统
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

圣乔ERP系统是杭州圣乔科技有限公司开发的一款企业级管理软件，旨在为企业提供一套全面、集成化的管理解决方案，帮助企业实现资源的优化配置和高效利用。圣乔ERP系统的 /erp/wap/../uploadFile.action 接口存在文件上传漏洞，未经身份验证的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FuploadFile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9FdownloadFile.action%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/3638342.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%9C%A3%E4%B9%94ERP/%E5%9C%A3%E4%B9%94ERP%E7%B3%BB%E7%BB%9Flogin.action%E5%AD%98%E5%9C%A8Struts2%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/2303_77176437/article/details/144506822
