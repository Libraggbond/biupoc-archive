---
title: 泛微E-Office /general/new_mytable/block_content.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 泛微
product: 泛微E-Office
published: '2025-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/635D8aUngXvYilACE21VjnyZaAv7Sfh7ARcO4eAXfiRx76YFgG37r-Hy4D2WJ84d_kYF5H-x-ey7DualAsvfU5Dat_MGVA7L-s9HpAjNEe5fHrUxgpU6WKGrTN-kg18xhw
references:
- https://mrxn.net/jswz/eoffice-general-new_mytable-block_content-sqli.html
- https://github.com/kk12-30/2025hvv
- https://ddpoc.com/
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://qkl.seebug.org/vuldb/ssvid-92296
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 泛微E-Office /general/new_mytable/block_content.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/635D8aUngXvYilACE21VjnyZaAv7Sfh7ARcO4eAXfiRx76YFgG37r-Hy4D2WJ84d_kYF5H-x-ey7DualAsvfU5Dat_MGVA7L-s9HpAjNEe5fHrUxgpU6WKGrTN-kg18xhw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：泛微E-Office
- **收录日期**：2025-03-21
- **PoC 状态**：Not yet public

## 描述

泛微E-Office是一款标准化的协同 OA 办公软件，泛微协同办公产品系列成员之一，旨在为企业提供移动化、无纸化、数字化的办公平台。该漏洞存在于泛微E-Office的 /general/new_mytable/block_content.php 接口，攻击者可以通过SQL注入获取数据库中的敏感信息（如管理员后台密码、用户个人信息），甚至在高权限下执行命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/eoffice-general-new_mytable-block_content-sqli.html
- https://github.com/kk12-30/2025hvv
- https://ddpoc.com/
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://qkl.seebug.org/vuldb/ssvid-92296
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
