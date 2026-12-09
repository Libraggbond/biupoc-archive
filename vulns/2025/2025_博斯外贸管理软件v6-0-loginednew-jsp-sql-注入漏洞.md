---
title: 博斯外贸管理软件V6.0 /loginednew.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,AI
vendor: ''
product: 博斯外贸管理软件
published: '2025-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tDAiLU_BzN7tpmoX3E4Dl4QEl67TY6gu2u6FY4M_pVkBUM5372Bdd0XaaT-HuMVk6HphgoWnPiyw2Gl5cRsimP_4fD6Xs6JbfBAbmoJcoCb8bck0KkNOPw
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8D%9A%E6%96%AF%E8%BD%AF%E4%BB%B6/%E5%8D%9A%E6%96%AF%E5%A4%96%E8%B4%B8%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6loginednew.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3660739.html
- https://blog.csdn.net/2303_77176437/article/details/144758731
- https://cn-sec.com/archives/3564267.html
- https://ddpoc.com/DVB-2024-8644.html
- https://github.com/Nriver/wy876-POC
- https://cn-sec.com/archives/3552640.html
---

# 博斯外贸管理软件V6.0 /loginednew.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tDAiLU_BzN7tpmoX3E4Dl4QEl67TY6gu2u6FY4M_pVkBUM5372Bdd0XaaT-HuMVk6HphgoWnPiyw2Gl5cRsimP_4fD6Xs6JbfBAbmoJcoCb8bck0KkNOPw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,AI
- **影响产品**：博斯外贸管理软件
- **收录日期**：2025-05-23
- **PoC 状态**：Not yet public

## 描述

博斯外贸管理软件V6.0是杭州博斯软件开发有限公司推出的一款针对外贸业务的管理软件。涵盖了外贸邮件CRM、外贸业务管理系统、外贸ERP等多个模块，能够全面满足外贸企业的业务需求。通过该软件，业务员可以自动生成出口订单，识别并录入进口订单，提高工作效率。同时，软件还支持统一管理多种费用，如装箱费、运费等，实现在线请款，使财务工作更加高效。软件具备智能化的管理功能，如自动识别订单、智能分析数据等，能够协助外贸企业更好地管理业务，减少人为错误。支持手机、IPAD等多种移动设备的使用，业务员可以随时随地进行业务操作，提高工作效率。博斯外贸管理软件V6.0 loginednew.jsp 接口存在SQL注入漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%8D%9A%E6%96%AF%E8%BD%AF%E4%BB%B6/%E5%8D%9A%E6%96%AF%E5%A4%96%E8%B4%B8%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6loginednew.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3660739.html
- https://blog.csdn.net/2303_77176437/article/details/144758731
- https://cn-sec.com/archives/3564267.html
- https://ddpoc.com/DVB-2024-8644.html
- https://github.com/Nriver/wy876-POC
- https://cn-sec.com/archives/3552640.html
