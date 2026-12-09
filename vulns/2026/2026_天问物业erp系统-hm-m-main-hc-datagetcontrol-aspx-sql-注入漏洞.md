---
title: 天问物业ERP系统 /HM/M_Main/HC/DataGetControl.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 天问
product: 天问物业ERP系统
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qYAD1CBDebhuEa0gTyWl2Q9wyQfk9xci5pJpDcMAwsTa2akoODmIWgdi8lFD5-tYDAW6jYKI4VNaedFNpO49YKVVljYrkRUPrVDCETW7WXGbEaTKfsGuft3O7DUuCWBE62H3
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9F/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FAreaAvatarDownLoad.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2440726
- https://www.ctfiot.com/78448.html
- https://www.ddpoc.com/DVB-2023-5716.html
- https://rivers.chaitin.cn/blog/cqj60n90lnedo7thpt5g
- https://www.secevery.com/toBugInfo?id=1815267493351170049
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9F/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FdocfileDownLoad.aspx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9F/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FAreaAvatarDownLoad.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 天问物业ERP系统 /HM/M_Main/HC/DataGetControl.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qYAD1CBDebhuEa0gTyWl2Q9wyQfk9xci5pJpDcMAwsTa2akoODmIWgdi8lFD5-tYDAW6jYKI4VNaedFNpO49YKVVljYrkRUPrVDCETW7WXGbEaTKfsGuft3O7DUuCWBE62H3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：天问物业ERP系统
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

天问物业ERP系统是一款面向物业服务企业的综合业务管理平台，主要用于住宅小区、商业楼宇、园区等场景下的物业收费、客户服务、房产资源、公告信息、日常办公等业务管理，帮助物业企业实现业务流程数字化和精细化运营。天问物业ERP系统 /HM/M_Main/HC/DataGetControl.aspx 接口存在SQL注入漏洞，攻击者可利用该漏洞获取数据库敏感信息，造成数据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9F/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FAreaAvatarDownLoad.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2440726
- https://www.ctfiot.com/78448.html
- https://www.ddpoc.com/DVB-2023-5716.html
- https://rivers.chaitin.cn/blog/cqj60n90lnedo7thpt5g
- https://www.secevery.com/toBugInfo?id=1815267493351170049
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9F/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FdocfileDownLoad.aspx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9F/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FAreaAvatarDownLoad.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
