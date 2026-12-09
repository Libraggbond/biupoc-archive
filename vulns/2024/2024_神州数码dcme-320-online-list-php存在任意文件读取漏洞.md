---
title: 神州数码DCME-320 online_list.php存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: 神州数码
product: 神州数码DCME-320
published: '2024-12-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Yp8J0yyvRMokjl-9fxXLdH7zZ_VjVR64l64iEYDumIB0R9iNe2LFd3MK4i0Ey8z_C2oBdrtcCztyu8zrvvk7B52i1aYjEvaIanbgKVadLeb7m694lbMNhm0JjDS5
references:
- https://www.ddpoc.com/DVB-2024-8606.html
- https://cn-sec.com/archives/3555544.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/DCN/%E7%A5%9E%E5%B7%9E%E6%95%B0%E7%A0%81DCN%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3online_list.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3532933.html
- https://cn-sec.com/archives/3513981.html
- https://axsec.blog.csdn.net/article/details/144524170
- https://www.tutusec.com/811.html
---

# 神州数码DCME-320 online_list.php存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Yp8J0yyvRMokjl-9fxXLdH7zZ_VjVR64l64iEYDumIB0R9iNe2LFd3MK4i0Ey8z_C2oBdrtcCztyu8zrvvk7B52i1aYjEvaIanbgKVadLeb7m694lbMNhm0JjDS5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：神州数码DCME-320
- **收录日期**：2024-12-17
- **PoC 状态**：Not yet public

## 描述

DCME-320多核出口网关是神州数码网络有限公司采用MIPS64位多核高性能处理器,结合专用ASIC交换芯片,针对多用户数、多流量、多业务种类的业务需求而推出的新一代高性能互联网出口网关。神州数码DCME-320online_list.php存在任意文件读取漏洞，攻击者可利用该漏洞获取系统敏感文件信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-8606.html
- https://cn-sec.com/archives/3555544.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/DCN/%E7%A5%9E%E5%B7%9E%E6%95%B0%E7%A0%81DCN%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3online_list.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3532933.html
- https://cn-sec.com/archives/3513981.html
- https://axsec.blog.csdn.net/article/details/144524170
- https://www.tutusec.com/811.html
