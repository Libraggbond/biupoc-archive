---
title: 迅饶科技 X2Modbus 网关 GetConfig 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: 迅饶科技X2Modbus网关
published: '2025-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TN5Yj7gDGOkTOmDS5hJItbH0IfgyVJuBfM1oahs80zzF0utYwbvgFXr1n9n0VsWa0pp_mOwCFOBtcSWBZILMzqRXPo9sQID--tHzx8TAateur97a
references:
- https://www.gm7.org/archives/88853
- https://www.ddpoc.com/DVB-2025-10120.html
- https://zone.ci/secarticles/wx/517449.html
- https://www.gm7.org/archives/78866
- https://bdziyi.com/66209/
- https://www.gm7.org/archives/78445
- https://cn-sec.com/archives/4475832.html
- https://cn-sec.com/archives/5158783.html
---

# 迅饶科技 X2Modbus 网关 GetConfig 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TN5Yj7gDGOkTOmDS5hJItbH0IfgyVJuBfM1oahs80zzF0utYwbvgFXr1n9n0VsWa0pp_mOwCFOBtcSWBZILMzqRXPo9sQID--tHzx8TAateur97a) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：迅饶科技X2Modbus网关
- **收录日期**：2025-09-02
- **PoC 状态**：Not yet public

## 描述

X2Modbus是上海迅饶自动化科技有限公司开发的一款功能很强大的协议转换网关，X2Modbus网关GetUser接口存存在信息泄露漏洞，未经身份验证的攻击者可利用此漏洞获取用户账号密码、邮箱服务器账号密码、数据库账号密码等凭证信息登录后台，使系统处于极不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/88853
- https://www.ddpoc.com/DVB-2025-10120.html
- https://zone.ci/secarticles/wx/517449.html
- https://www.gm7.org/archives/78866
- https://bdziyi.com/66209/
- https://www.gm7.org/archives/78445
- https://cn-sec.com/archives/4475832.html
- https://cn-sec.com/archives/5158783.html
