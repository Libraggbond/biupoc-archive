---
title: 装盟科技家装ERP管理系统 Budget.asmx接口getBudMaterial存在SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 装盟科技家装ERP管理系统
published: '2025-04-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yQSX1RBzukkbHnOY4tbCf4ikSKOAu1TMtCXY4QG44VJAWr8CU-UvMOWBQAJ8F2VPW-UlqMzbYQx2VTMP6lAmVviGcKyNt_-0uakDuwxOHaHPYYxHNXSVEhGzfuDzJibfAerDj11U5pahPhA
references:
- https://ddpoc.com/DVB-2025-9051.html
- https://avd.aliyun.com/detail?id=AVD-2021-896512
- https://stack.chaitin.com/vuldb/detail/e56e3085-07d1-4ba1-a203-5dc18dce6051
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-57615
- https://ddpoc.com/DVB-2022-3479.html
- https://ddpoc.com/DVB-2021-2671.html
---

# 装盟科技家装ERP管理系统 Budget.asmx接口getBudMaterial存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yQSX1RBzukkbHnOY4tbCf4ikSKOAu1TMtCXY4QG44VJAWr8CU-UvMOWBQAJ8F2VPW-UlqMzbYQx2VTMP6lAmVviGcKyNt_-0uakDuwxOHaHPYYxHNXSVEhGzfuDzJibfAerDj11U5pahPhA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：装盟科技家装ERP管理系统
- **收录日期**：2025-04-07
- **PoC 状态**：Not yet public

## 描述

装盟科技家装ERP管理系统 Budget.asmx接口getBudMaterial 存在SQL注入，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9051.html
- https://avd.aliyun.com/detail?id=AVD-2021-896512
- https://stack.chaitin.com/vuldb/detail/e56e3085-07d1-4ba1-a203-5dc18dce6051
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-57615
- https://ddpoc.com/DVB-2022-3479.html
- https://ddpoc.com/DVB-2021-2671.html
