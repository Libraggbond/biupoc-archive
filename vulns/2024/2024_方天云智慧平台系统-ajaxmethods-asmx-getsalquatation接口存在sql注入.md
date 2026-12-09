---
title: 方天云智慧平台系统/AjaxMethods.asmx/GetSalQuatation接口存在SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 方天云智慧平台系统
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SgFnRcapPKa-qCLgxrv7NLro5tvfxNNCmvzp7ZaTARHcRVMw2jWAClCpTxBVN-ocfReJCQJIHxmGBkpbplIbq9eeSZ8EGxYq_qBJrHWY7tNovozbhLxLEay3ey70eB2xYEmGeJBmkXDftw8J
references:
- https://ddpoc.com/DVB-2024-7774.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9F/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9FGetCompanyItem%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9F/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9FGetCustomerLinkman%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/month/2024/07/01
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://ddpoc.com/DVB-2024-7711.html
- https://blog.csdn.net/liboshi123/article/details/146109167
- https://www.6cloudtech.com/portal/article/index/id/1325.html
---

# 方天云智慧平台系统/AjaxMethods.asmx/GetSalQuatation接口存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SgFnRcapPKa-qCLgxrv7NLro5tvfxNNCmvzp7ZaTARHcRVMw2jWAClCpTxBVN-ocfReJCQJIHxmGBkpbplIbq9eeSZ8EGxYq_qBJrHWY7tNovozbhLxLEay3ey70eB2xYEmGeJBmkXDftw8J) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：方天云智慧平台系统
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

方天软件集团（FinderSoft）始创于1996年，方天软件倡导企业全面性的e化解決方案，提供ERP（企业资源规划）、MES（车间执行系统）、APS（先进规划与排程）、PLM（产品生命周期）、CRM（客户关系管理）、SCM（供应链协同）、OA（在线办公软件）等，方天云智慧平台系统/AjaxMethods.asmx/GetSalQuatation接口存在SQL注入，攻击者可获取数据库敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-7774.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9F/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9FGetCompanyItem%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9F/%E6%96%B9%E5%A4%A9%E4%BA%91%E6%99%BA%E6%85%A7%E5%B9%B3%E5%8F%B0%E7%B3%BB%E7%BB%9FGetCustomerLinkman%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/month/2024/07/01
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://ddpoc.com/DVB-2024-7711.html
- https://blog.csdn.net/liboshi123/article/details/146109167
- https://www.6cloudtech.com/portal/article/index/id/1325.html
