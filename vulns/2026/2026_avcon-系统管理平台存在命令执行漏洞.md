---
title: AVCON-系统管理平台存在命令执行漏洞
cve: ''
severity: 高危
type: 命令注入
vendor: ''
product: AVCON系统管理平台
published: '2026-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-WV8HESwGLkDtA1SNCDOkDdTXiAC0dgqxsbA8p6x60DODGo-HMCnZMp6ps3I1I1rQXZJ7U50mKqH5h4gBZWC4_yYfs5TFZZMELuC
references:
- https://zhuanlan.zhihu.com/p/626793428
- https://www.ddpoc.com/DVB-2021-4284.html
- https://github.com/Sec-Fork/POC-20250106
- https://zhuanlan.zhihu.com/p/626215120
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/AVCON/avcon%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC/blob/main/AVCON/AVCON-%E7%B3%BB%E7%BB%9F%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0download.action%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2232235.html
---

# AVCON-系统管理平台存在命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-WV8HESwGLkDtA1SNCDOkDdTXiAC0dgqxsbA8p6x60DODGo-HMCnZMp6ps3I1I1rQXZJ7U50mKqH5h4gBZWC4_yYfs5TFZZMELuC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令注入
- **影响产品**：AVCON系统管理平台
- **收录日期**：2026-05-14
- **PoC 状态**：Not yet public

## 描述

AVCON-系统管理平台接口os_DataBaseRestore存在命令执行漏洞，攻击者可以获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/626793428
- https://www.ddpoc.com/DVB-2021-4284.html
- https://github.com/Sec-Fork/POC-20250106
- https://zhuanlan.zhihu.com/p/626215120
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/AVCON/avcon%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC/blob/main/AVCON/AVCON-%E7%B3%BB%E7%BB%9F%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0download.action%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2232235.html
