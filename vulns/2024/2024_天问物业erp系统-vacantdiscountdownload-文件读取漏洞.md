---
title: 天问物业ERP系统 VacantDiscountDownLoad 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2024
vendor: 天问
product: 天问物业ERP系统
published: '2024-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U3AHXKvTdUNIF6xUxM0JrzdHhgLyxaFF9zdwmjKFPRylP5Nt7F7dXLxy5DiPBLMkRodcQeH12nS27I5J5uoQpH5Wjpl_W2O2tEUmMC4_jYiRI5HcfBnPjxuY
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9F/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FVacantDiscountDownLoad%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7670.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FVacantDiscountDownLoad%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_33331244/article/details/140660578
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- https://www.secevery.com/toBugInfo?id=1815999821664919554
- https://cn-sec.com/archives/3019183.html
- https://cloud.tencent.com/developer/article/2440726
---

# 天问物业ERP系统 VacantDiscountDownLoad 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U3AHXKvTdUNIF6xUxM0JrzdHhgLyxaFF9zdwmjKFPRylP5Nt7F7dXLxy5DiPBLMkRodcQeH12nS27I5J5uoQpH5Wjpl_W2O2tEUmMC4_jYiRI5HcfBnPjxuY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2024
- **影响产品**：天问物业ERP系统
- **收录日期**：2024-08-08
- **PoC 状态**：Not yet public

## 描述

天问互联科技有限公司以软件开发和技术服务为基础，建立物业ERP应用系统，向物管公司提供旨在降低成本、保障品质、提升效能为目标的智慧物管整体解决方案，实现物管公司的管理升级；以平台搭建和资源整合为基础，建立社区O2O服务平台，向物管公司提供旨在完善服务、方便业主、增加收益为目标的智慧小区综合服务平台，实现物业公司的服务转型。天问物业ERP系统，其VacantDiscountDownLoad&nbsp;接口存在任意文件读取漏洞，允许攻击者读取服务器上任意文件或目录内容，会造成危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9F/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FVacantDiscountDownLoad%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7670.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FVacantDiscountDownLoad%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_33331244/article/details/140660578
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- https://www.secevery.com/toBugInfo?id=1815999821664919554
- https://cn-sec.com/archives/3019183.html
- https://cloud.tencent.com/developer/article/2440726
