---
title: 建文工程项目管理软件 ProjectMap 存在SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 建文工程项目管理软件ProjectMap
published: '2025-11-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2LVW0nEuBTFvbC6G-vxt3AS3PlpYJinqey_clRGT70A2QtrcUrEottWhz2gG79ZfvP3xO2NbVVVXAoCvrmR5jZ64kyQiLvY5v8C9A0B7qXOuvJHPCUer79ULIw
references:
- https://ddpoc.com/DVB-2025-10373.html
- https://cn-sec.com/archives/4806573.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FBusinessManger.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3028786.html
- https://www.ddpoc.com/DVB-2023-5626.html
- https://cn-sec.com/archives/3028817.html
- https://github.com/adminlove520/vulnerability/blob/main/J18-2%E5%BB%BA%E6%96%87-%E5%B7%A5%E7%A8%8B%E9%A1%B9%E7%9B%AE%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6-SQL.pdf
---

# 建文工程项目管理软件 ProjectMap 存在SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2LVW0nEuBTFvbC6G-vxt3AS3PlpYJinqey_clRGT70A2QtrcUrEottWhz2gG79ZfvP3xO2NbVVVXAoCvrmR5jZ64kyQiLvY5v8C9A0B7qXOuvJHPCUer79ULIw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：建文工程项目管理软件ProjectMap
- **收录日期**：2025-11-24
- **PoC 状态**：Not yet public

## 描述

建文工程项目管理软件 ProjectMap接口处存在SQL注入漏洞，攻击者可通过该漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10373.html
- https://cn-sec.com/archives/4806573.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FBusinessManger.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3028786.html
- https://www.ddpoc.com/DVB-2023-5626.html
- https://cn-sec.com/archives/3028817.html
- https://github.com/adminlove520/vulnerability/blob/main/J18-2%E5%BB%BA%E6%96%87-%E5%B7%A5%E7%A8%8B%E9%A1%B9%E7%9B%AE%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6-SQL.pdf
