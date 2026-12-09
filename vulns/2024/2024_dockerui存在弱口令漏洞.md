---
title: DockerUI存在弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: docker
published: '2024-12-11'
poc: Public
language: http
source: https://www.ddpoc.com/DVB-2024-8576.html
biupoc_url: https://poc.biu.life/ti/rVZcMt80KnjDczE0aqyAJcsA66SKIsJ0LCaT5lut3r91EeQWrXZRSDMx3iywBV05VDk9h_SZdGg
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/DockerUI/DockerUI%E5%AD%98%E5%9C%A8%E5%BC%B1%E5%8F%A3%E4%BB%A4%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8576.html
- https://blog.csdn.net/weixin_72586863
- https://github.com/Nriver/wy876-POC
- https://wiki.shikangsi.com/profile/440/?page=5
- https://www.6cloudtech.com/portal/article/index/id/1433.html
---

# DockerUI存在弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rVZcMt80KnjDczE0aqyAJcsA66SKIsJ0LCaT5lut3r91EeQWrXZRSDMx3iywBV05VDk9h_SZdGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：docker
- **收录日期**：2024-12-11
- **PoC 状态**：Public

## 描述

DockerUI是一款开源的、强大的、轻量级的Docker管理工具。DockerUI覆盖了 docker cli 命令行 95%以上的命令功能，通过可视化的界面，即使是不熟悉docker命令的用户也可以非常方便的进行Docker和DockerSwarm集群进行管理和维护。DockerUI存在弱口令漏洞，攻击者可利用此漏洞进入后台进行任意操作。

## PoC

```http
# DockerUI存在弱口令漏洞

DockerUI是一款开源的、强大的、轻量级的Docker管理工具。DockerUI覆盖了 docker cli 命令行 95% 以上的命令功能，通过可视化的界面，即使是不熟悉docker命令的用户也可以非常方便的进行Docker和Docker Swarm集群进行管理和维护。



## fofa

```javascript

"static/common/js/ui.js"

```



![](https://cdn.nlark.com/yuque/0/2024/png/1622799/1733724458922-5e7e71e5-70c8-412f-98a3-33fe85af2e92.png)



## poc

```java

ginghan/123456

```



![](https://cdn.nlark.com/yuque/0/2024/png/1622799/1733724482416-c8af339c-f4e7-424e-a4b8-48d7c01af37c.png)
```

独立文件：[`pocs/2024/2024_dockerui存在弱口令漏洞.http`](../../pocs/2024/2024_dockerui存在弱口令漏洞.http)


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/DockerUI/DockerUI%E5%AD%98%E5%9C%A8%E5%BC%B1%E5%8F%A3%E4%BB%A4%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8576.html
- https://blog.csdn.net/weixin_72586863
- https://github.com/Nriver/wy876-POC
- https://wiki.shikangsi.com/profile/440/?page=5
- https://www.6cloudtech.com/portal/article/index/id/1433.html
