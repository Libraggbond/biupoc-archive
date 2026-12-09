---
title: 飞鱼星上网行为管理系统企业版 send_order 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 飞鱼星上网行为管理系统企业版
published: '2024-03-20 20:11:16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0HjkVNcE12ytassGgUJ21LPLSsESg3jC03xA4_xlvzRsFv-Jh36_ey5mYEtvjDWbEXRrL_4lKVPnWmYj8GgsK0NJogwJ-qSqz0eUs9s5I2IuIPwLYUHiyubDP7OD2jUqOv2n8jFABAKn
references:
- https://blog.csdn.net/qq_34780861/article/details/136923440
- https://blog.csdn.net/qq_39894062/article/details/137018495
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/feiyuxing/feiyuxing-multiple-service-gateway-rce.yaml
- https://cn-sec.com/archives/2599871.html
- https://cn-sec.com/archives/2641439.html
- https://cn-sec.com/archives/2746140.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E9%B1%BC%E6%98%9F/%E9%A3%9E%E9%B1%BC%E6%98%9F%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BC%81%E4%B8%9A%E7%89%88%E5%89%8D%E5%8F%B0RCE.md
- https://github.com/adminlove520/vulnerability/blob/main/F3-1%E9%A3%9E%E9%B1%BC%E6%98%9F-%E4%BC%81%E4%B8%9A%E7%BA%A7%E6%99%BA%E8%83%BD%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-RCE.pdf
---

# 飞鱼星上网行为管理系统企业版 send_order 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0HjkVNcE12ytassGgUJ21LPLSsESg3jC03xA4_xlvzRsFv-Jh36_ey5mYEtvjDWbEXRrL_4lKVPnWmYj8GgsK0NJogwJ-qSqz0eUs9s5I2IuIPwLYUHiyubDP7OD2jUqOv2n8jFABAKn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：飞鱼星上网行为管理系统企业版
- **收录日期**：2024-03-20 20:11:16
- **PoC 状态**：Not yet public

## 描述

飞鱼星上网行为管理系统企业版 send_order 远程命令执行漏洞，攻击者可利用此漏洞获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_34780861/article/details/136923440
- https://blog.csdn.net/qq_39894062/article/details/137018495
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/feiyuxing/feiyuxing-multiple-service-gateway-rce.yaml
- https://cn-sec.com/archives/2599871.html
- https://cn-sec.com/archives/2641439.html
- https://cn-sec.com/archives/2746140.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%A3%9E%E9%B1%BC%E6%98%9F/%E9%A3%9E%E9%B1%BC%E6%98%9F%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BC%81%E4%B8%9A%E7%89%88%E5%89%8D%E5%8F%B0RCE.md
- https://github.com/adminlove520/vulnerability/blob/main/F3-1%E9%A3%9E%E9%B1%BC%E6%98%9F-%E4%BC%81%E4%B8%9A%E7%BA%A7%E6%99%BA%E8%83%BD%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-RCE.pdf
