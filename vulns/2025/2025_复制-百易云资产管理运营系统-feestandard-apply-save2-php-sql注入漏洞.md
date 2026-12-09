---
title: 【复制】百易云资产管理运营系统 feeStandard.Apply.save2.php SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 百易
product: 百易云资产管理运营系统
published: '2025-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5ueF3EWYz-itR6dye1tWULUoUMldc9SQL_VxNpobMDZMd7zs_o2FpFn3FfUcbrTb2W-OoPOFLFmCKBrgZnIm_8Rp_m6RxApKffM_O0hsSgBNWLzkxxRTQwcAsO75g7oZrYk6xPdgACnba6h6J3gy21_XvVU
references:
- https://mrxn.net/jswz/baiyishequ-adminx-feeStandard-Apply-save2-sqli.html
- https://ddpoc.com/DVB-2025-8922.html
- https://blog.csdn.net/user_hs/article/details/146178694
- https://cn-sec.com/archives/4156802.html
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 【复制】百易云资产管理运营系统 feeStandard.Apply.save2.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5ueF3EWYz-itR6dye1tWULUoUMldc9SQL_VxNpobMDZMd7zs_o2FpFn3FfUcbrTb2W-OoPOFLFmCKBrgZnIm_8Rp_m6RxApKffM_O0hsSgBNWLzkxxRTQwcAsO75g7oZrYk6xPdgACnba6h6J3gy21_XvVU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：百易云资产管理运营系统
- **收录日期**：2025-03-04
- **PoC 状态**：Not yet public

## 描述

百易云资产管理运营系统 feeStandard.Apply.save2.php 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/baiyishequ-adminx-feeStandard-Apply-save2-sqli.html
- https://ddpoc.com/DVB-2025-8922.html
- https://blog.csdn.net/user_hs/article/details/146178694
- https://cn-sec.com/archives/4156802.html
- https://github.com/Mr-xn/Penetration_Testing_POC
