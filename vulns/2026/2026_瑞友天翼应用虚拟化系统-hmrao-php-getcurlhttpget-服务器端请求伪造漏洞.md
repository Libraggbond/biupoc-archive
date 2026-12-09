---
title: 瑞友天翼应用虚拟化系统 /hmrao.php getCurlHttpGet 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: 瑞友天翼
product: 瑞友天翼应用虚拟化系统
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yPQM3nZ_C5_74hbWlYoftElPhClCtvYxhKF7KzknXrmvdQiPEOIn1WGzyZZzBQx2oR4O7dmaJlev4quWm0LeLhtFxrR9NYVBIlygyKwmODTTtS5ivgKgthXKTDVl_ZVjClqQFAvOFRpB6bG6rWeONho8FlfA
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fappsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/hetianlab/p/18281128
- https://0xf4n9x.github.io/realor-tianyi-multiple-sqli2rce.html
- https://blog.csdn.net/m0_46699477/article/details/138814960
- https://y4tacker.github.io/2024/05/07/year/2024/5/%E6%B5%85%E6%9E%90%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
---

# 瑞友天翼应用虚拟化系统 /hmrao.php getCurlHttpGet 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yPQM3nZ_C5_74hbWlYoftElPhClCtvYxhKF7KzknXrmvdQiPEOIn1WGzyZZzBQx2oR4O7dmaJlev4quWm0LeLhtFxrR9NYVBIlygyKwmODTTtS5ivgKgthXKTDVl_ZVjClqQFAvOFRpB6bG6rWeONho8FlfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：瑞友天翼应用虚拟化系统
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

瑞友天翼应用虚拟化系统是西安瑞友信息技术资讯有限公司推出的企业级应用虚拟化平台，广泛应用于政府、教育、金融、医疗等行业，支持将传统桌面应用发布为云端服务，实现集中管理与远程访问。该系统 /hmrao.php 接口的 getCurlHttpGet 功能存在服务器端请求伪造漏洞，攻击者可使服务器向任意地址发起 HTTP 请求。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fappsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/hetianlab/p/18281128
- https://0xf4n9x.github.io/realor-tianyi-multiple-sqli2rce.html
- https://blog.csdn.net/m0_46699477/article/details/138814960
- https://y4tacker.github.io/2024/05/07/year/2024/5/%E6%B5%85%E6%9E%90%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
