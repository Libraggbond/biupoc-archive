---
title: 赛蓝企业管理系统 GetCssFile 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 赛蓝
product: 赛蓝企业管理系统
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tFmWC7C-lU9jZTR4YcvuCUkziuU0L9zOC8v9aUBv4RF74HT_D4krbmJg7LSbDtgOkdnZ3KyGNYK61Q2DrC_M89OsHtZJ0dQpQ1OCQ1utAe2FdGRZ06uA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetCssFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7804.html
- https://47.114.112.33/DVB-2024-7804.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.secevery.com/toBugInfo?id=1815977169827045378
- https://cn-sec.com/archives/2941367.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://github.com/Seven1an/CailsoftVulCheck
- https://gitea.com/Run0nceEx/POC
---

# 赛蓝企业管理系统 GetCssFile 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tFmWC7C-lU9jZTR4YcvuCUkziuU0L9zOC8v9aUBv4RF74HT_D4krbmJg7LSbDtgOkdnZ3KyGNYK61Q2DrC_M89OsHtZJ0dQpQ1OCQ1utAe2FdGRZ06uA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：赛蓝企业管理系统
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%B5%9B%E8%93%9D%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetCssFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7804.html
- https://47.114.112.33/DVB-2024-7804.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.secevery.com/toBugInfo?id=1815977169827045378
- https://cn-sec.com/archives/2941367.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://github.com/Seven1an/CailsoftVulCheck
- https://gitea.com/Run0nceEx/POC
