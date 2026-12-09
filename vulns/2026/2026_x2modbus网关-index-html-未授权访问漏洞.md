---
title: X2Modbus网关 /index.html 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: X2Modbus网关
published: '2026-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jbWLgijjyQbwBM8YaftvBfEJoWqqDOsuOVIXC0YgbRefn23GOhrFdkhpzRyXxr0tH_E1j7wXldhEMQmutN-_nS8Z4VxN7J0rOJgm
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/X2Modbus/X2Modbus%E7%BD%91%E5%85%B3GetUser%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214031
- https://blog.csdn.net/m0_66808441/article/details/146780488
- https://cn-sec.com/archives/3002559.html
- https://github.com/Nriver/wy876-POC
- https://zhuanlan.zhihu.com/p/4249525215
- https://www.cnblogs.com/LeouMaster/category/2398099.html
---

# X2Modbus网关 /index.html 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jbWLgijjyQbwBM8YaftvBfEJoWqqDOsuOVIXC0YgbRefn23GOhrFdkhpzRyXxr0tH_E1j7wXldhEMQmutN-_nS8Z4VxN7J0rOJgm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：X2Modbus网关
- **收录日期**：2026-01-23
- **PoC 状态**：Not yet public

## 描述

X2Modbus是上海迅饶自动化科技有限公司开发的一款功能很强大的协议转换网关， 这里的X代表各家不同的通信协议， 2是To的谐音表示转换， Modbus就是最终支持的标准协议是Modbus协议。用户可以根据现场设备的通信协议进行配置，转成标准的Modbus协议。在PC端仿真运行无误后，上传到硬件协议转换网关。上海迅饶自动化科技有限公司X2Modbus网关未授权访问漏洞，无需登录，直接访问后台管理首页即可获得80%的后台管理权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/X2Modbus/X2Modbus%E7%BD%91%E5%85%B3GetUser%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214031
- https://blog.csdn.net/m0_66808441/article/details/146780488
- https://cn-sec.com/archives/3002559.html
- https://github.com/Nriver/wy876-POC
- https://zhuanlan.zhihu.com/p/4249525215
- https://www.cnblogs.com/LeouMaster/category/2398099.html
