---
title: 蓝凌OA sysNotifyTodoWebService 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: landray
product: 蓝凌EKP
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oi-lwCdL9b3zqDVZ7qmgcsYD2GJkbuD11K724EDD9BSTg8AOyLZa7LETHUs2sg6apwTkLD_NARhKWEqApz5fC1eo9T5z-yuZZMI8UcGP6ipJI_xF
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://cn-sec.com/archives/3603413.html
- https://ddpoc.com/DVB-2024-8630.html
- https://cn-sec.com/archives/3746474.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8COA-EKP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3hrStaffWebService%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 蓝凌OA sysNotifyTodoWebService 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oi-lwCdL9b3zqDVZ7qmgcsYD2GJkbuD11K724EDD9BSTg8AOyLZa7LETHUs2sg6apwTkLD_NARhKWEqApz5fC1eo9T5z-yuZZMI8UcGP6ipJI_xF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：蓝凌EKP
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://cn-sec.com/archives/3603413.html
- https://ddpoc.com/DVB-2024-8630.html
- https://cn-sec.com/archives/3746474.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8COA-EKP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3hrStaffWebService%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
