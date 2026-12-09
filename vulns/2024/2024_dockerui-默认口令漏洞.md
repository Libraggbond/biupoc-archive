---
title: DockerUI 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: DockerUI
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fHlqJczC5DyRtbPaiPW-Yynu_WyiTaM7KIf5vNHjCROs8ix4ek1D6JFy9uPSzNNOQuowtuwm
references:
- https://cn-sec.com/archives/3485756.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/DockerUI/DockerUI%E5%AD%98%E5%9C%A8%E5%BC%B1%E5%8F%A3%E4%BB%A4%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8576.html
- https://blog.csdn.net/Hacker_Oldv/article/details/145550045
- https://www.cnblogs.com/TMesh/p/18677004
- https://github.com/Nriver/wy876-POC
- https://github.com/qingchenhh/dicer/blob/main/%E5%B8%B8%E8%A7%81%E7%9A%84%E7%B3%BB%E7%BB%9F(%E8%AE%BE%E5%A4%87)%E9%BB%98%E8%AE%A4%E5%8F%A3%E4%BB%A4%E6%94%B6%E9%9B%86.md
---

# DockerUI 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fHlqJczC5DyRtbPaiPW-Yynu_WyiTaM7KIf5vNHjCROs8ix4ek1D6JFy9uPSzNNOQuowtuwm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：DockerUI
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

DockerUI 是一款开源的、强大的、轻量级的 Docker 管理工具。该漏洞存在于 DockerUI 的默认口令配置中，默认凭据为 "ginghan/123456"。攻击者可以利用默认口令登录后台，直接拉取镜像、管理容器和网络环境，可能导致敏感数据泄露和系统被恶意控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3485756.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/DockerUI/DockerUI%E5%AD%98%E5%9C%A8%E5%BC%B1%E5%8F%A3%E4%BB%A4%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8576.html
- https://blog.csdn.net/Hacker_Oldv/article/details/145550045
- https://www.cnblogs.com/TMesh/p/18677004
- https://github.com/Nriver/wy876-POC
- https://github.com/qingchenhh/dicer/blob/main/%E5%B8%B8%E8%A7%81%E7%9A%84%E7%B3%BB%E7%BB%9F(%E8%AE%BE%E5%A4%87)%E9%BB%98%E8%AE%A4%E5%8F%A3%E4%BB%A4%E6%94%B6%E9%9B%86.md
