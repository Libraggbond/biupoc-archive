---
title: 瀚霖科技股份有限公司ISS-7000 v2网关login_handler.cgi存在命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 瀚霖科技股份有限公司ISS-7000 v2网关
published: '2024-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2pP_i4PxaE1XeEnPz0w3U-7VCHSWFPH-GfHyVv6q7UIfE4lMOfRFpf4Pf1cg2IVOzZplEKBGnEqYkh5LWaxT6IuDHErEqAsm3C8ugOop_pacCalab0-QOERd5oK7zhuDNqZ2SUn8pFVY7SqlcWrqTOKZng
references:
- https://cn-sec.com/archives/4044591.html
- https://www.ddpoc.com/DVB-2024-8429.html
- https://www.yingjikeji.cn/sys-nd/647.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%80%9A%E9%9C%96%E7%A7%91%E6%8A%80%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/HANDLINK-ISS-7000v2%E7%BD%91%E5%85%B3login_handler.cgi%E6%9C%AA%E6%8E%88%E6%9D%83RCE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%80%9A%E9%9C%96%E7%A7%91%E6%8A%80%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/HANDLINK-ISS-7000v2%E7%BD%91%E5%85%B3login_handler.cgi%E6%9C%AA%E6%8E%88%E6%9D%83RCE%E6%BC%8F%E6%B4%9E.md
- https://www.6cloudtech.com/portal/article/index/id/1410.html
- https://www.6cloudtech.com/portal/article/index/id/1377.html
---

# 瀚霖科技股份有限公司ISS-7000 v2网关login_handler.cgi存在命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2pP_i4PxaE1XeEnPz0w3U-7VCHSWFPH-GfHyVv6q7UIfE4lMOfRFpf4Pf1cg2IVOzZplEKBGnEqYkh5LWaxT6IuDHErEqAsm3C8ugOop_pacCalab0-QOERd5oK7zhuDNqZ2SUn8pFVY7SqlcWrqTOKZng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：瀚霖科技股份有限公司ISS-7000 v2网关
- **收录日期**：2024-11-07
- **PoC 状态**：Not yet public

## 描述

ISS-7000v2网络网关服务器是台高性能的网关，提供各类酒店网络认证计费的完整解决方案。由于智慧手机与平板电脑日渐普及，人们工作之时开始使用随身携带的设备，因此无线网络也成为网络使用者基本服务的项目。ISS-7000v2可登录300至1000终端设备同时上网，并发量是一般设备的好几倍。为了提供安全上网服务，本公司专利技术所设计的动态使用者帐户生成器，能避免非使用者侵入酒店内部网络。台湾瀚霖科技股份有限公司ISS-7000v2在其固件版本1.00.06 和1.00.08中存在命令执行漏洞，可以获取服务器权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4044591.html
- https://www.ddpoc.com/DVB-2024-8429.html
- https://www.yingjikeji.cn/sys-nd/647.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%80%9A%E9%9C%96%E7%A7%91%E6%8A%80%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/HANDLINK-ISS-7000v2%E7%BD%91%E5%85%B3login_handler.cgi%E6%9C%AA%E6%8E%88%E6%9D%83RCE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%80%9A%E9%9C%96%E7%A7%91%E6%8A%80%E8%82%A1%E4%BB%BD%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/HANDLINK-ISS-7000v2%E7%BD%91%E5%85%B3login_handler.cgi%E6%9C%AA%E6%8E%88%E6%9D%83RCE%E6%BC%8F%E6%B4%9E.md
- https://www.6cloudtech.com/portal/article/index/id/1410.html
- https://www.6cloudtech.com/portal/article/index/id/1377.html
